"""Busca híbrida local para o especialista Fluig. O Codex sintetiza as evidências."""
import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import re
import unicodedata
import acervo
from collections import Counter

os.environ['HF_HUB_OFFLINE'] = '1'
os.environ['TOKENIZERS_PARALLELISM'] = 'false'
import numpy as np
import pypdfium2 as pdf
import torch
from transformers import AutoModel, AutoTokenizer

BASE = Path(__file__).resolve().parent
HOME = Path.home()
REV = 'd128750597153bb5987e10b1c3493a34e5a4502a'
MODEL = HOME / '.cache/huggingface/hub/models--intfloat--multilingual-e5-base/snapshots' / REV
CACHE = HOME / 'AppData/Local/FluigRAG'
INDEX = CACHE / ('fluig-' + hashlib.sha256(str(BASE).encode()).hexdigest()[:10] + '.npz')
STOP = set('a e de o os as da do dos das no na nos nas um uma por para com em que qual quais quem como quando onde ao se ou eu meu minha sobre tenho posso fazer sao foi tem ser esse essa esse isso esta este entre'.split())

def terms(s):
    s = unicodedata.normalize('NFKD', s.lower()).encode('ascii','ignore').decode()
    return [x for x in re.findall('[a-z0-9_]+', s) if x not in STOP]

def sources():
    catalogo=BASE.parent/'CATALOGO-FLUIGGERS.md'
    if catalogo.is_file():
        yield catalogo,'geral','catálogo da comunidade, sem homologação'
    for p in sorted((BASE.parent/'skills').glob('fluig-*/**/*.md')):
        yield p, 'geral', 'orientação interna'
    for p in sorted((BASE/'fontes').rglob('*')):
        if p.is_file() and p.suffix.lower() in ('.pdf','.txt','.md'):
            yield p,'geral','comunidade' if p.name=='git-mantra.pdf' else 'referência local'
    for p in sorted((BASE/'cliente').rglob('*')):
        if p.is_file() and p.suffix.lower() in ('.pdf','.txt','.md'):
            yield p,'cliente','material restrito do cliente'

def pages(path):
    if path==BASE.parent/'CATALOGO-FLUIGGERS.md':
        for linha in path.read_text(encoding='utf-8-sig').splitlines():
            if linha.startswith('| ') and 'https://fluiggers.com.br/t/' in linha:
                nome=linha.split('|')[1].strip().split('](')[0].lstrip('[')
                yield nome,linha.strip(' |')
    elif path.suffix.lower()=='.pdf':
        with pdf.PdfDocument(path) as doc:
            for i in range(len(doc)):
                page=doc[i]
                tp=page.get_textpage()
                s=tp.get_text_bounded()
                tp.close()
                page.close()
                yield f'p. {i+1}',s
    else:
        raw=path.read_text(encoding='utf-8-sig')
        raw=re.sub(r'\A---\n.*?\n---\n','',raw,flags=re.S)
        raw=raw.split('## Fontes para conferir')[0]
        for section in re.split(r'(?m)(?=^##? )',raw):
            if section.strip():
                yield section.strip().splitlines()[0].strip('# ')[:90],section

def chunks(s):
    words=s.split()
    while words:
        end=min(126,len(words))
        if end<len(words):
            end=next((i for i in range(end,78,-1) if words[i-1].endswith(('.','?','!'))),end)
        yield ' '.join(words[:end])
        if end==len(words):
            break
        words=words[end-20:]

def records():
    for path,scope,kind in sources():
        title=path.parent.name if path.name=='SKILL.md' else path.stem
        for loc,s in pages(path):
            if scope=='geral':
                s=re.sub(r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}', '[email omitido]', s)
                acervo.check(s,path)
            if not s.strip():
                print('Página sem texto:',path.name,loc)
            for numero,part in enumerate(chunks(s),1):
                yield dict(title=title,source=str(path),loc=loc,scope=scope,kind=kind,
                           trecho=numero,text=part)
    yield from acervo.library()
    yield from acervo.code()

class Encoder:
    def __init__(self):
        torch.set_num_threads(min(6,os.cpu_count() or 1))
        self.tok=AutoTokenizer.from_pretrained(str(MODEL),local_files_only=True)
        self.model=AutoModel.from_pretrained(str(MODEL),local_files_only=True).eval()

    @torch.inference_mode()
    def encode(self, texts, prefix):
        vectors=[]
        for i in range(0,len(texts),6):
            batch=self.tok([prefix+v for v in texts[i:i+6]],padding=True,truncation=True,max_length=512,return_tensors='pt')
            hidden=self.model(**batch).last_hidden_state
            mask=batch['attention_mask'].unsqueeze(-1)
            vec=(hidden*mask).sum(1)/mask.sum(1)
            vectors.append(torch.nn.functional.normalize(vec,dim=1).numpy())
        return np.vstack(vectors)

def build(enc):
    docs=list(records())
    if not docs:
        raise ValueError('Nenhuma fonte legível')
    cache={}
    if INDEX.exists():
        with np.load(INDEX,allow_pickle=False) as db:
            if db['rev'].item()==REV:
                cache={ (d['scope'],acervo.passage(d)):v for d,v in zip(json.loads(db['docs'].item()),db['vectors']) }
    keys=[(d['scope'],acervo.passage(d)) for d in docs]
    missing=list(dict.fromkeys(k for k in keys if k not in cache))
    print(len(missing),'vetores novos,',len(set(keys))-len(missing),'reutilizados',flush=True)
    if missing:
        cache.update(zip(missing,enc.encode([k[1] for k in missing],'passage: ')))
    vec=np.stack([cache[k] for k in keys])
    CACHE.mkdir(parents=True,exist_ok=True)
    tmp=INDEX.with_suffix(f'.{os.getpid()}.npz')
    np.savez_compressed(tmp,docs=json.dumps(docs,ensure_ascii=False),vectors=vec,rev=REV)
    tmp.replace(INDEX)
    print(len(set(d['source'] for d in docs)),'arquivos,',len(docs),'trechos',dict(Counter(d['scope'] for d in docs)),vec.shape,INDEX)

def load(scope):
    with np.load(INDEX,allow_pickle=False) as db:
        if db['rev'].item()!=REV:
            raise ValueError('Reindexe após mudar o modelo')
        docs=json.loads(db['docs'].item())
        keep=[i for i,d in enumerate(docs) if d['scope'] in ('geral',scope)]
        return [docs[i] for i in keep],db['vectors'][keep]

def vocabulary(d):
    s=d['title']+' '+d['text']+' '+d['loc']+' '+d.get('source_id','')
    return Counter(terms(s)+[part for t in terms(d['title']) if '_' in t for part in t.split('_') if part not in STOP])

def search(enc,question,scope='geral',k=5):
    query=set(terms(question))
    if not query:
        return []
    # Os exemplos e propostas não atestam a configuração ativa de clientes.
    if (query & {'real','reais','producao','implantado','publicado','configurado'}
            and query & {'servidor','grupo','grupos','url','senha','endpoint','credencial'}
            and not query & {'configurar','verificar','testar','validar','procedimento','documentacao'}):
        return []
    docs,vec=load(scope)
    semantic=vec@enc.encode([question],'query: ')[0]
    vocab=[vocabulary(d) for d in docs]
    lengths=[sum(c.values()) for c in vocab]
    avg=sum(lengths)/len(docs)
    lex=np.zeros(len(docs))
    for t in query:
        df=sum(t in c for c in vocab)
        idf=math.log(1+(len(docs)-df+.5)/(df+.5))
        for i,c in enumerate(vocab):
            lex[i]+=idf*c[t]*2.2/(c[t]+1.2*(.25+.75*lengths[i]/avg))
    scores=semantic+.15*lex/max(lex.max(),1)
    tech={t for t in query if '_' in t or re.search(r'\d',t) or t.startswith(('ds','wf','vinculos','validateform','displayfields','enablefields','beforesend'))}
    intent=query & {'projeto','codigo','arquivo','funcao','dataset','js','html','css','process','xml','sql','campo','gateway','diagrama','atividade','fluxo','evento'}
    identifiers={t for t in query if t.startswith(('ds_','wf_'))}
    if identifiers and not any(identifiers.intersection(v) for v in vocab):
        return []
    for i,d in enumerate(docs):
        hit=query.intersection(vocab[i])
        if d.get('collection')=='codigo':
            project=set(terms(d['project'].replace('_',' ')))-{'fluig'}
            specific=bool(project & query)
            if not (hit & tech or specific and intent or len(hit)>=2 and intent):
                scores[i]=-1
                continue
            scores[i]+=(.12 if specific else -.16)+(.10 if tech & hit else 0)
            scores[i]+=.12*len(hit)/len(query)
            if any(t in d['title'].lower() for t in tech):scores[i]+=.12
            if Path(d['source']).suffix[1:] in query:scores[i]+=.08
        elif d.get('collection')=='biblioteca':
            if d['status'] in ('BLOCKED','REJECTED','PENDING','DUPLICATE'):
                scores[i]=-1
                continue
            scores[i]-=.05
            if d['source_id'].lower() in query:scores[i]+=.2
        if d['scope']==scope and scope!='geral':scores[i]+=.04
    out=[]
    seen=set()
    counts=Counter()
    for i in np.argsort(-scores):
        if scores[i]<0:continue
        d=docs[i]
        if d.get('collection') and counts[d['source']]>=2:continue
        if d.get('collection')=='codigo' and d['text'] in seen:continue
        key=(d['source'],d['loc'])
        if key in seen or (lex[i]==0 and semantic[i]<.84):
            continue
        # Uma palavra em comum pode ser incidental em perguntas mais longas.
        if len(query)>=3 and len(query.intersection(vocab[i]))<2 and semantic[i]<.80 and not tech.intersection(vocab[i]):
            continue
        seen.add(key)
        counts[d['source']]+=1
        if d.get('collection')=='codigo':seen.add(d['text'])
        out.append(dict(d,similaridade=round(float(semantic[i]),4),bm25=round(lex[i].item(),3)))
        if len(out)==k:
            break
    return out

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('acao',choices=['indexar','consultar'])
    cli.add_argument('pergunta',nargs='?')
    cli.add_argument('--escopo',choices=['geral','cliente'],default='geral')
    cli.add_argument('-k',type=int,default=5,choices=range(1,16))
    args=cli.parse_args()
    if args.acao=='indexar':
        build(Encoder())
    else:
        if not args.pergunta:
            cli.error('Informe uma pergunta')
        if not INDEX.exists():
            cli.error('Execute indexar primeiro')
        print(json.dumps(search(Encoder(),args.pergunta,args.escopo,args.k),ensure_ascii=False,indent=2))

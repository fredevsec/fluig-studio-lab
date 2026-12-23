"""Leitura local dos resumos autorais e fontes de projetos selecionadas."""
import csv,json,re,hashlib
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
LIB=ROOT/'fluig-knowledge'
STUDIO=ROOT/'eclipse-fluig'
SENSITIVE=re.compile(r'(?i)-----BEGIN .*PRIVATE KEY|(?:password|senha|token|secret|api_key)\s*[:=]\s*["\'][^"\']+|[\w.+-]+@[\w.-]+\.[a-z]{2,}')
PRIVADOS=ROOT/'termos-privados.local.txt'
TERMOS=[t.strip().lower() for t in PRIVADOS.read_text(encoding='utf-8-sig').splitlines() if t.strip()] if PRIVADOS.is_file() else []
def check(text,path):
    if SENSITIVE.search(text) or any(t in text.lower() for t in TERMOS):
        raise ValueError(f'Revisar dado privado antes de indexar {path}')

def library():
    with (LIB/'inventory/manifest.csv').open(encoding='utf-8-sig') as f:
        manifest={x['id']:x for x in csv.DictReader(f)}
    files={}
    for line in (LIB/'indexes/source_index.jsonl').read_text(encoding='utf8').splitlines():
        d=json.loads(line)
        p=(LIB/d['path']).resolve()
        if p.suffix!='.md' or not any(p.is_relative_to(LIB/k) for k in ('knowledge','examples/original-implementations')):
            raise ValueError(p)
        if p not in files: files[p]=p.read_text(encoding='utf8').splitlines()
        a,b=d['lines']
        raw='\n'.join(files[p][a-1:b])
        if raw.strip()!=d['text'].strip():raise ValueError(f'Regerar índice da biblioteca para {p}')
        check(raw,p)
        meta=manifest.get(d['source_id'],{})
        yield dict(title=d['title'],source=str(p),loc=f"{d['section']} · L{a}–{b}",scope='geral',
            kind='síntese local • '+d['subject'],trecho=a,text=raw,collection='biblioteca',
            source_id=d['source_id'],version=d['version'],license=d['license'],refs=d['refs'],
            url=meta.get('source_url',''),status=meta.get('status',''))

def selected():
    yield ROOT/'laboratorio/consultas_rm.sql','Laboratório RM'
    for name in ('dataset.js','operacoes.js','dicionario.csv','cenarios.js','homologacao.csv'):
        p=ROOT/'laboratorio/fases'/name
        if p.is_file() and not p.is_symlink():yield p,'Laboratório ERP'
    for area in ['piloto','luna-38']:
        for project in sorted((STUDIO/area/'projetos').glob('Fluig_*')):
            if project.is_symlink() or project.is_junction():continue
            code=project.name[6:]
            for pattern in ['.project','README.md',f'forms/{code}/*.html',f'forms/{code}/*.css',
                            f'forms/{code}/*.js',f'forms/{code}/events/*.js','datasets/*.js',
                            'workflow/diagrams/*.process','workflow/scripts/*.js','workflow/*.xml']:
                for p in sorted(project.glob(pattern)):
                    if p.is_file() and p.resolve().is_relative_to(project):
                        yield p,project.name

def slices(p,text):
    if p.name=='homologacao.csv':
        for i,row in enumerate(csv.reader(text.splitlines()[1:],delimiter=';'),2):
            if len(row)!=8 or row[4:]!=['Pendente','','','']:
                raise ValueError(f'Mantenha evidências de clientes fora do modelo geral, linha {i}')
            caso,fase,acao,esperado=row[:4]
            yield i,f'{caso} · L{i}',f'{caso} fase {fase} | {acao} | Esperado: {esperado} | Pendente'
        return
    if p.name=='dicionario.csv':
        for i,row in enumerate(csv.DictReader(text.splitlines(),delimiter=';'),2):
            yield i,f"{row['ERP']} {row['entidade']} {row['campo']} · L{i}",' | '.join(row.values())
        return
    if p.suffix=='.process':
        tree=ET.fromstring(text)
        for node in tree[1:]:
            t=node.tag.split('}')[-1]
            if t in ['BpmnSwimLane','SequenceFlow']:continue
            nid=node.get('id')
            location=next(i for i,l in enumerate(text.splitlines(),1) if f'id="{nid}"' in l)
            paths=[f"{n.get('id')} → {n.get('targetRef')}" for n in tree if n.get('sourceRef')==nid]
            if node.get('condition'):
                paths=[f"{c.findtext('expression')} → {c.findtext('targetTask')}" for c in ET.fromstring(node.get('condition'))]
            label=f"{nid} {node.get('name','')}"
            yield location,label+' · L'+str(location),' '.join([t,label,node.get('managerMechanism',''),*paths])
        return
    if p.suffix=='.html':
        for i,line in enumerate(text.splitlines(),1):
            for match in re.finditer(r'<(?:input|textarea|select)\b[^>]*\bname="([^"]+)"[^>]*>',line):
                yield i,f'campo {match[1]} · L{i}',match[0]
        return
    lines=text.splitlines()
    start=0
    for i in range(1,len(lines)+1):
        if i==len(lines) or i-start>=20 or re.match(r'^function \w+',lines[i]):
            chunk='\n'.join(lines[start:i]).strip()
            if chunk:yield start+1,f'L{start+1}–{i}',chunk
            start=i

def code():
    for p,project in selected():
        text=p.read_text(encoding='utf-8-sig')
        check(text,p)
        digest=hashlib.sha256(text.encode()).hexdigest()
        for i,loc,body in slices(p,text):
            yield dict(title=project+' • '+p.name,project=project,source=str(p),loc=loc,
                scope='geral',kind='roteiro sem execução' if p.name=='homologacao.csv' else 'implementação local sem homologação',trecho=i,text=body,
                collection='codigo',revision=digest)

def passage(d):
    if d.get('collection')=='codigo':
        return d['title'].replace('_',' ')+' '+('fluxo de atividades' if d['source'].endswith('.process') else 'formulário' if d['source'].endswith('.html') else d['text'][:110])
    if d.get('collection')=='biblioteca':
        return d['title']+' '+d['loc'].split(' · L')[0]+' '+d['text'][:180]
    return d['title']+' '+d['text']

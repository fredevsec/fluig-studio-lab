from diagrama import *
from formulario import formulario
from previa import previa
import sys,zipfile,json,io,hashlib,subprocess
from html import escape
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base.parent/'laboratorio'))
from processo import analisar
downloads=Path(sys.argv[1]) if len(sys.argv)>1 else Path.home()/'Downloads'
# Nome do formulário exportado que serve de modelo. Arquivo local, fora do Git.
nome_modelo=(base/'modelo.local.txt').read_text(encoding='utf8').strip()
model=downloads/f'wf_{nome_modelo.lower()}.process'
forms=zipfile.ZipFile(downloads/(nome_modelo+'.zip'))
# Identificadores do modelo de origem que não podem sobrar na entrega. Arquivo local, fora do Git.
proibidos=[t.strip().lower().encode() for t in (base.parent/'termos-privados.local.txt').read_text(encoding='utf-8-sig').splitlines() if t.strip()]
assert proibidos
reference=analisar(model.read_bytes())
assert not reference['alertas']
actions={a:b for a,*b in (s.split('|') for s in (base/'atividades.txt').read_text(encoding='utf8').splitlines())}
out=base/'entrega'
out.mkdir(exist_ok=True)
def pack(items):
    buffer=io.BytesIO()
    with zipfile.ZipFile(buffer,'w') as zip:
        for k,b in items.items():
            zip.writestr(zipfile.ZipInfo(k,(2026,12,14,12,0,0)),b,zipfile.ZIP_DEFLATED)
    return buffer.getvalue()
def check(xml,code,actions,files):
    inv=analisar(xml)
    assert not inv['alertas'],inv
    root=ET.fromstring(xml)
    assert root[1].get('cardIndex')==code and root[1].get('formSource')=='local'
    obj={e.get('id'):e for e in root[2:]}
    def resolve(path):
        cur=root[0]
        for part in path.split('/')[2:]:
            tag,_,i=part[1:].partition('.')
            cur=cur.findall(tag)[int(i or 0)]
        return cur
    for e in root[0].iter():
        for v in e.attrib.values():
            if v.startswith('/0/'):
                for path in v.split():resolve(path)
    assert {resolve(v).get('businessObjects') for v in root[0].get('pictogramLinks').split()}==set(obj)
    for c in root[0].findall('connections'):
        k=c.find('link').get('businessObjects')
        for side,key,attr in [('start','sourceRef','outgoing'),('end','targetRef','incoming')]:
            a=c.get(side)
            ident=resolve(a.rsplit('/',1)[0]).find('link').get('businessObjects')
            assert ident==obj[k].get(key) and k in obj[ident].get(attr).split()
            assert k in [resolve(q).find('link').get('businessObjects') for q in resolve(a).get(attr+'Connections').split()]
    html=files[code+'.html'].decode()
    routes={}
    for e in root:
        if not e.get('condition'):continue
        targets=set()
        for item in ET.fromstring(e.get('condition')):
            expr=item.findtext('expression')
            field,value=re.fullmatch(r'hAPI.getCardValue\("(\w+)"\) == "(\w+)"',expr).groups()
            assert f'name="{field}"' in html and f'value="{value}"' in html
            target=item.findtext('targetTask')
            targets.add(target)
            routes.setdefault(field,{})[value]=target
        assert targets=={obj[q].get('targetRef') for q in e.get('outgoing').split()}
    assert len(routes)==len(actions)
    assert all(key not in (xml+b''.join(files.values())).lower() for key in proibidos)
    return inv,routes
catalog=[];tests=[];archives={};allfiles={};codes=set()
for f in sorted((base.parent/'fluig-knowledge/examples/original-implementations').glob('*/*/projeto.json')):
    p=json.loads(f.read_text(encoding='utf8'))
    area,slug=p['id'].split('/')
    code=slug.replace('-','_')
    assert code not in codes
    codes.add(code)
    tasks=actions[slug]
    xml=diagrama(model,p,code,tasks)
    files=formulario(forms,p,code,tasks)
    inv,routes=check(xml,code,tasks,files)
    tests.append(dict(code=code,exemplo={chave(k).replace('e_mail','email'):v for k,v in p['exemplo'].items()},routes=routes,scripts={k:v.decode() for k,v in files.items() if k.endswith('.js')}))
    zipped=pack({code+'/':b'',code+'/events/':b'',**{code+'/'+k:v for k,v in files.items()}})
    with zipfile.ZipFile(io.BytesIO(zipped)) as z:
        assert z.testzip() is None and len(z.namelist())==10
    folder=out/area/slug
    folder.mkdir(parents=True,exist_ok=True)
    process='wf_'+code+'.process'
    form=code+'.zip'
    doc=[f"# {p['categoria']} • {p['nome']}",p['problema'],f"Vínculo local proposto • {code}. Gestores • grp_gestao_{chave(area)}.",'## Atividades','- 0 ou 5 • Abertura. 6 • Corrigir e reenviar para a primeira análise.']
    for s,role,action in zip([7,9,10],p['papeis'],tasks):
        mecanismo='solicitante_transferivel' if role=='Solicitante' else f'grp_{chave(area)}_{chave(role)}'
        doc.append(f'- {s} • {role} • {action} • {mecanismo}')
    doc+=['## Campos da abertura e correção']+['- '+k+' • '+v['nome'] for k,v in zip(tests[-1]['exemplo'],p['campos'])]
    doc+=['## Teste de aceite',f"Aprovar na ordem indicada. Resultado esperado no negócio • {p['saida']}. Somente o fluxo interno está modelado. Nenhum dado é enviado a outros sistemas.",'Recusar com motivo encerra com cancelamento. Devolver exige motivo. Reenviar limpa decisões e justificativas do formulário. Verificar histórico, papéis, prazos e auditoria antes de publicar.','Conferir o mecanismo solicitante_transferivel na correção. Ajustar grupos e expediente na homologação.']
    package={process:xml,form:zipped,'README.md':'\n\n'.join(doc).encode(),'fluxo.svg':previa(p,tasks).encode()}
    for name,b in package.items():
        (folder/name).write_bytes(b)
        key=p['id']+'/'+name
        allfiles[key]=b
        archives.setdefault(area,{})[slug+'/'+name]=b
    catalog.append(dict(id=p['id'],nome=p['nome'],area=p['categoria'],tasks=tasks,roles=p['papeis'],process=process,form=form,transicoes=len(inv['transicoes'])))
assert len(tests)==39 and len(archives)==12
subprocess.run(['node',str(base/'testar.js')],input=json.dumps(tests).encode(),check=True)
for area,data in archives.items():(out/(area+'.zip')).write_bytes(pack(data))
def report(name,data):
    allfiles[name]=data.encode()
    (out/name).write_bytes(allfiles[name])
report('manifesto.json',json.dumps(catalog,ensure_ascii=False,indent=2))
report('LEIA-ME.md',(base/'guia.md').read_text(encoding='utf8'))
cards=[]
for p in catalog:
    route=''.join(f'<div><small>{r}</small><b>{a}</b></div>' for r,a in zip(p['roles'],p['tasks']))
    k=p['id']
    cards.append(f"""<article><small>{p['area']}</small><h2>{p['nome']}</h2><section>{route}</section>
    <a href="{k}/fluxo.svg" target="_blank" style="margin:12px 0">Ver diagrama ↗</a>
    <footer><a href="{k}/{p['process']}" download>Fluxo .process</a><a href="{k}/{p['form']}" download>Formulário ZIP</a><a href="{k}/README.md">Ficha</a></footer></article>""")
report('index.html',(base/'modelo.html').read_text(encoding='utf8').replace('CARDS','\n'.join(cards)).replace('AREAS',''.join(f'<a href="{k}.zip" download>{k.capitalize()}</a>' for k in archives)))
report('SHA256.txt','\n'.join(hashlib.sha256(b).hexdigest()+'  '+k for k,b in allfiles.items()))
# Os pacotes por categoria também acompanham o índice no arquivo completo.
for k in archives:allfiles[k+'.zip']=(out/(k+'.zip')).read_bytes()
bundle=base/'Fluig-39-fluxos.zip'
bundle.write_bytes(pack(allfiles))
with zipfile.ZipFile(bundle) as z:assert z.testzip() is None
print('OK',len(tests),'fluxos',len(archives),'segmentos',sum(x['transicoes'] for x in catalog),'transições',bundle.stat().st_size,'bytes')

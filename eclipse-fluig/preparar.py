"""Gera um pacote novo a partir dos pares verificados em fluxos-studio."""
from pathlib import Path
import json,sys,io,zipfile,re,subprocess,csv,hashlib
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape
base=Path(__file__).resolve().parent
root=base.parent
src=root/'fluxos-studio'/'entrega'
sys.path.insert(0,str(root/'laboratorio'))
from processo import analisar
out=base/'projetos'
table=base/'grupos.csv'
mapping={}
if table.exists():
    with table.open(encoding='utf-8-sig') as f:
        for row in csv.DictReader(f,delimiter=';'):
            mapping[row['grupo_proposto']]=row['grupo_destino'].strip()
records=[];cases=[];groups={};bundle={}
def project(name):
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<projectDescription>
  <name>{name}</name>
  <comment>Fluig Voyager 2.0.0</comment>
  <projects/>
  <buildSpec>
    <buildCommand>
      <name>org.eclipse.wst.jsdt.core.javascriptValidator</name>
      <arguments/>
    </buildCommand>
  </buildSpec>
  <natures>
    <nature>org.eclipse.wst.jsdt.core.jsNature</nature>
    <nature>com.totvs.tds.ecm.designer.nature</nature>
  </natures>
</projectDescription>
"""
def workflow(data,code):
    for _,(p,u) in ET.iterparse(io.BytesIO(data),events=['start-ns']):ET.register_namespace(p,u)
    tree=ET.fromstring(data)
    tree.set('xmlns:al','http://eclipse.org/graphiti/mm/algorithms')
    proc=tree[1]
    assert proc.get('cardIndex')==code and proc.get('formSource')=='local'
    assert proc.get('id')=='wf_'+code and not proc.get('serverId')
    roles=[];routes={}
    for obj in tree[1:]:
        if obj.get('managerMechanism')=='solicitante_transferivel':
            obj.set('managerMechanism','Executor Atividade')
            obj.set('managerAssignmentControllerString','<org.eclipse.bpmn2.impl.AssignmentControllerExecutorMechanism>\n  <idNode>startevent5</idNode>\n  <returns>1</returns>\n  <mechanismName>Executor Atividade</mechanismName>\n</org.eclipse.bpmn2.impl.AssignmentControllerExecutorMechanism>')
        for attr in ('managerAssignmentController','managerAssignmentControllerString'):
            if not obj.get(attr):continue
            conf=ET.fromstring(obj.get(attr))
            g=conf.find('groupId')
            if g is None:continue
            key=g.text
            groups.setdefault(key,set()).add(code)
            g.text=mapping.get(key) or key
            obj.set(attr,ET.tostring(conf,encoding='unicode'))
            roles.append(f"- {obj.get('id')} • {obj.get('name')} • {g.text}")
        if obj.get('condition'):
            for item in ET.fromstring(obj.get('condition')):
                field,v=re.fullmatch(r'hAPI.getCardValue\("(\w+)"\) == "(\w+)"',item.findtext('expression')).groups()
                routes.setdefault(field,{})[v]=item.findtext('targetTask')
    xml=ET.tostring(tree,encoding='ASCII',xml_declaration=True)
    assert not analisar(xml)['alertas'] and b'solicitante_transferivel' not in xml
    return xml,roles,routes
for p in json.loads((src/'manifesto.json').read_text(encoding='utf8')):
    folder=src/p['id']
    code=p['form'][:-4]
    name='Fluig_'+code
    xml,roles,routes=workflow((folder/p['process']).read_bytes(),code)
    files={'.project':project(name).encode(),'.settings/org.eclipse.core.resources.prefs':b'eclipse.preferences.version=1\nencoding/<project>=UTF-8\n','workflow/diagrams/'+p['process']:xml}
    scripts={}
    with zipfile.ZipFile(folder/p['form']) as z:
        for path in z.namelist():
            if path.endswith('/'):continue
            assert re.fullmatch(re.escape(code)+r'/(?:events/)?[\w.]+',path)
            data=z.read(path)
            if path.endswith('.js'):
                script=data.decode()
                if path.endswith('validateForm.js'):
                    script=script.replace('if(String(getValue("WKCompletTask"))!=="true")return;', '''if(String(getValue("WKCompletTask"))!=="true")return;''')
                scripts[path.split('/',1)[1]]=script
                data=script.encode()
            if path.endswith('.metadata'):assert data.endswith((code+'.html').encode()) and b'Servidor' not in data
            files['forms/'+path]=data
    html=files['forms/'+code+'/'+code+'.html'].decode()
    for path in re.findall(r'(?:src|href)="([^"/][^"]*)"',html):assert 'forms/'+code+'/'+path in files
    ids=re.findall(r'\bid="([^"]+)"',html)
    assert len(ids)==len(set(ids)) and all(k in ids for k in routes)
    pdata=json.loads((root/'fluig-knowledge/examples/original-implementations'/p['id']/'projeto.json').read_text(encoding='utf8'))
    fields=json.loads(scripts['events/validateForm.js'].split('var campos = ')[1].split(', etapas = ')[0])
    assert len(fields)==len(pdata['exemplo']) and all(k in ids for k in fields)
    sample=dict(zip(fields,pdata['exemplo'].values()))
    cases.append(dict(code=code,exemplo=sample,routes=routes,scripts=scripts))
    readme=f"""# {p['nome']} • {p['area']}

Alvo informado • Voyager 2.0.0. Processo wf_{code}. Formulário local {code}.

## Atribuições para conferir

"""+'\n'.join(roles)+f"""

A correção volta ao executor do início. A correção reenviada invalida as decisões anteriores. Confirmar histórico, grupo de gestores e acesso por unidade. Recusa cancela o fluxo.

## Ensaio em homologação

Abra a solicitação, salve rascunho, reabra e envie. Verifique cada etapa na ordem {' → '.join(p['tasks'])}. Em cada análise tente devolver sem motivo e confirme o bloqueio. Devolva com motivo e confira o retorno. Teste recusa e aprovação final em solicitações separadas. Confira a persistência e os participantes na Central de Tarefas.

O processo cobre decisões humanas. O objetivo “{pdata['saida']}” não implica execução automática em sistemas externos.
"""
    files['README.md']=readme.encode()
    files['fluxo.svg']=(folder/'fluxo.svg').read_bytes()
    assert ET.fromstring(files['.project']).findtext('name')==name
    for sub in ['datasets','workflow/scripts','workflow/assignment','workflow/layout_email','events']:
        (out/name/sub).mkdir(parents=True,exist_ok=True)
        bundle[name+'/'+sub+'/']=b''
    for path,data in files.items():
        dest=out/name/path
        dest.parent.mkdir(exist_ok=True,parents=True)
        if dest.exists() and dest.read_bytes()!=data and '--regenerar' not in sys.argv:
            raise RuntimeError('Arquivo já existe com mudanças. Preserve os ajustes antes de regenerar: '+str(dest))
        dest.write_bytes(data)
        bundle[name+'/'+path]=data
    records.append([p['area'],name,'wf_'+code,code,p['transicoes']])
assert len(records)==len(set(r[1] for r in records))==39
if not table.exists():
    with table.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f,delimiter=';');w.writerow(['grupo_proposto','grupo_destino','projetos'])
        for g,codes in sorted(groups.items()):w.writerow([g,'',','.join(sorted(codes))])
with (base/'inventario.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.writer(f,delimiter=';');w.writerow(['Segmento','Projeto','Processo','Formulario','Transicoes']);w.writerows(records)
subprocess.run(['node',str(root/'fluxos-studio/testar.js')],input=json.dumps(cases).encode(),check=True)
archive=base/'Fluig-Eclipse-39.zip'
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as z:
    for path,data in bundle.items():z.writestr(path,data)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None and all(z.read(k)==v for k,v in bundle.items())
print('ZIP',archive.name,hashlib.sha256(archive.read_bytes()).hexdigest())
print(len(records),'projetos.',len(groups),'grupos.',sum(not mapping.get(k) for k in groups),'sem mapeamento.')

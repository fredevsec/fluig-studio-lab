from pathlib import Path
import re, json, zipfile, sys, csv, xml.etree.ElementTree as ET
base=Path(__file__).resolve().parent
orig=base.parent
root=orig.parent
sys.path.insert(0,str(root/'laboratorio'))
from processo import analisar
css=(orig/'piloto/projetos/Fluig_ferias/forms/ferias/stylesheet.css').read_text(encoding='utf8').replace('#ferias','#pedido')
css+='\n#pedido [hidden]{display:none!important} #pedido #resumo:not(:empty){display:block;background:#edf8f4;color:#175348;padding:12px;margin-top:12px} #pedido .grade>div{min-width:0} #pedido .grade:before,#pedido .grade:after{display:none}\n'
delegados={'cotacao':'fornecedor_a unitario_a fornecedor_b unitario_b','gestao_de_chamados':'solucao','nao_conformidades':'causa acao_corretiva','aprovacoes_documentais':'parecer','homologacao':'analise','avaliacao':'nota parecer'}
tests=[];items={};groups={};links=[];sets={}
def save(path,data):
    path.parent.mkdir(exist_ok=True,parents=True)
    if isinstance(data,str):data=data.encode()
    if path.exists() and path.read_bytes()!=data and '--regenerar' not in sys.argv:raise RuntimeError('Preserve as edições antes de regenerar '+str(path))
    path.write_bytes(data)
def pacote(name,files):
    with zipfile.ZipFile(base/name,'w',zipfile.ZIP_DEFLATED) as z:
        for k,v in files.items():z.writestr(k,v)
    with zipfile.ZipFile(base/name) as z:assert z.testzip() is None
for p in json.loads((root/'fluxos-studio/entrega/manifesto.json').read_text(encoding='utf8')):
    code=p['form'][:-4]
    if code=='ferias':continue
    name='Fluig_'+code
    source=orig/'projetos'/name
    dest=base/'projetos'/name
    files={x.relative_to(source).as_posix():x.read_bytes() if x.name=='.metadata' else x.read_text(encoding='utf-8-sig') for x in source.rglob('*') if x.is_file()}
    diagram=files['workflow/diagrams/'+p['process']].encode()
    inv=analisar(diagram)
    assert not inv['alertas'] and inv['formulario']=='local'
    obj=ET.fromstring(diagram)
    assert obj[1].get('cardIndex')==code
    routes={}
    for node in obj:
        for attr in ('managerAssignmentController','managerAssignmentControllerString'):
            if node.get(attr):
                g=ET.fromstring(node.get(attr)).findtext('groupId')
                if g:groups.setdefault(g,set()).add(code)
        if node.get('condition'):
            for item in ET.fromstring(node.get('condition')):
                field,val=re.fullmatch(r'hAPI.getCardValue\("(\w+)"\) == "(\w+)"',item.findtext('expression')).groups()
                target=item.findtext('targetTask')
                assert [node.get('id'),target] in inv['transicoes']
                routes.setdefault(field,{})[val]=target
    stages=[int(k.split('_')[1]) for k in routes]
    prefix='forms/'+code+'/'
    def get(k):return files[prefix+k]
    def put(k,v):files[prefix+k]=v
    html=get(code+'.html')
    schema=json.loads(get('beforeSendValidate.js').split('var campos = ')[1].split(', etapas = ')[0])
    sample=json.loads((root/'fluig-knowledge/examples/original-implementations'/p['id']/'projeto.json').read_text(encoding='utf8'))['exemplo']
    assigned=delegados.get(code,'').split()
    assert set(assigned)<=set(schema)
    spans=re.findall(r'<section .*?</section>',html,re.S)
    def section(t,body,key=''):return f'<section {key}><h2>{t}</h2><div class="grade">{body}</div></section>'
    controls={re.search(r'for="(\w+)"',s)[1]:s.replace('class="col-sm-6 form-group"','').replace('Candidato fictício','Candidato') for s in re.findall(r'<div class="col-sm-6 form-group">.*?</div>',html)}
    body='<form id="pedido" name="form" role="form"><header><span>'+p['area'].upper()+'</span><h1>'+p['nome']+'</h1><p id="fase"></p></header><div id="aviso" role="alert"></div>'
    body+=section('Solicitante',''.join(controls[k] for k in ['nomeSolicitante','matSolicitante','emailSolicitante','idProcesso']))
    body+=section('Dados da solicitação',''.join(controls[k] for k in schema if k not in assigned))
    if assigned:body+=section(p['tasks'][0],''.join(controls[k] for k in assigned),'id="tecnico"')
    body+='<output id="resumo" aria-live="polite"></output>'
    titles={}
    for n,role,act in zip(stages,p['roles'],p['tasks']):
        titles[n]=role+' • '+act
        body+=section(titles[n],controls['decisao_'+str(n)]+controls['motivo_'+str(n)],f'id="etapa_{n}"')
    body+='<textarea id="historicoCorrecoes" name="historicoCorrecoes" hidden readonly></textarea><section id="historico"><h2>Devoluções anteriores</h2><pre id="memoria"></pre></section><footer>Fluxo interno de análise. A conclusão não executa operações em sistemas externos.</footer></form></div></body></html>'
    html=html.split('<form ')[0]+body
    put(code+'.html',html);put('stylesheet.css',css)
    config='var tecnicos='+json.dumps(assigned)+', titulos='+json.dumps(titles,ensure_ascii=False)+';\n'
    enable=config+get('events/enableFields.js').replace('edit && (s===0||s===5||s===6)','edit && (tecnicos.indexOf(k)>=0?s===7:(s===0||s===5||s===6))').replace('"idProcesso"]','"idProcesso","historicoCorrecoes"]')
    assert enable.count('historicoCorrecoes')==1 and 'tecnicos.indexOf(k)>=0?s===7' in enable
    put('events/enableFields.js',enable)
    common=config+get('beforeSendValidate.js').split('var beforeSendValidate')[0]
    common=common.replace('function conferir(s,ler)','function conferir(s,ler,todos)').replace('var f=campos[k]', 'if(!todos&&tecnicos.indexOf(k)>=0)continue;\n   var f=campos[k]').replace('if(campos.fornecedor_a','if(todos&&campos.fornecedor_a').replace('campos.validade &&','campos.validade && (todos||!campos.analise) &&')
    common=common.replace('if(d==="aprovar"&&campos.unitario_a', '''if(v("motivo_"+s).length>1000)return "Justificativa muito longa.";
  if(d==="aprovar"){
   var erro=conferir(5,ler,true);
   if(erro)return erro;
  }
  if(d==="aprovar"&&campos.unitario_a''')
    common=common.replace('v("validade")<v("analise")||v("validade")<v("ocorrencia")','v("validade")<v(campos.analise?"analise":"ocorrencia")')
    put('beforeSendValidate.js',common+'''var beforeSendValidate=function(numState,nextState){
 var msg=conferir(Number(window.etapaAtual==null?numState:window.etapaAtual),function(k){
  var e=document.getElementById(k);return e?e.value:"";
 });
 if(msg)throw msg;
 return true;
};''')
    aceite=[n for n,role in zip(stages,p['roles']) if role=='Solicitante']
    segregacao='var doSolicitante='+json.dumps(aceite)+';\n'+(root/'fluxos-studio/segregacao.js').read_text(encoding='utf8')
    put('events/validateForm.js',common+segregacao+r'''
function validateForm(form){
 if(String(getValue("WKCompletTask"))!=="true")return;
 var s=Number(getValue("WKNumState")),i,a;
 function v(k){return String(form.getValue(k)||"");}
 var erro=conferir(s,v);
 if(erro)throw erro;
 if(s===0||s===5||s===6){
  if(s===6){
   var history=v("historicoCorrecoes");
   for(i=0;i<etapas.length;i++){
    a=etapas[i];
    if(v("decisao_"+a)==="devolver")history+=titulos[a]+" • "+v("motivo_"+a)+"\n";
   }
   form.setValue("historicoCorrecoes",history);
  }else{
   var u=fluigAPI.getUserService().getCurrent();
   form.setValue("matSolicitante",String(getValue("WKUser")));
   form.setValue("nomeSolicitante",String(u.getFullName()));
   form.setValue("emailSolicitante",String(u.getEmail()||""));
   form.setValue("historicoCorrecoes","");
  }
  for(i=0;i<tecnicos.length;i++)form.setValue(tecnicos[i],"");
  for(i=0;i<etapas.length;i++){
   form.setValue("decisao_"+etapas[i],"");
   form.setValue("motivo_"+etapas[i],"");
  }
 }else{
  for(i=0;i<etapas.length&&etapas[i]!==s;i++){
   if(v("decisao_"+etapas[i])!=="aprovar")throw "Aprovação anterior pendente.";
  }
  impedirAutoaprovacao(form,s);
 }
}''')
    custom=get('customizado.js').split(' if(window.etapaAtual===6)')[0].replace('document.addEventListener("DOMContentLoaded",function(){',';(function(){\n function atualizar(){')
    custom+="""
 var s=window.etapaAtual,view=window.somenteLeitura;
 function el(k){return document.getElementById(k);}
 el("fase").textContent=view?"Consulta":titulos[s]||(s===6?"Correção":"Abertura");
 el("historico").hidden=!val("historicoCorrecoes");
 el("memoria").textContent=val("historicoCorrecoes");
 el("aviso").textContent="";
 if(el("tecnico"))el("tecnico").hidden=!view&&(s===0||s===5);
 etapas.forEach(function(a){
  el("etapa_"+a).hidden=!view&&a!==s&&!val("decisao_"+a);
  if(s===6&&val("decisao_"+a)==="devolver")el("aviso").textContent="Revise o pedido e reenvie para nova análise. "+val("motivo_"+a);
 });
 el("pedido").oninput=resumo;resumo();
 }
 window.atualizarPedido=atualizar;
 if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",atualizar);else atualizar();
})();"""
    put('customizado.js',custom)
    files['README.md']+='\n## Edição por etapa\n\nAbertura e correção • '+', '.join(schema[k][0] for k in schema if k not in assigned)+'.\n\n'+('Primeira análise • '+', '.join(schema[k][0] for k in assigned)+'. Após correção, preencher novamente.\n' if assigned else '')+'\nCada etapa decide e justifica. A correção preserva o motivo, limpa decisões e exige nova análise. Validar atribuições, prazos e permissões no servidor.\n'
    for sub in ['datasets','workflow/scripts','workflow/assignment','workflow/layout_email','events']:
        (dest/sub).mkdir(parents=True,exist_ok=True)
        items[name+'/'+sub+'/']=b''
    for k,data in files.items():
        save(dest/k,data);items[name+'/'+k]=data
    sets.setdefault(p['id'].split('/')[0],[]).append(name)
    example=dict(zip(schema,sample.values()))
    tests.append(dict(code=code,example=example,assigned=assigned,stages=stages,routes=routes))
    demo=re.sub(r'<script.*?</script>|<link[^>]+>','',html,flags=re.S).replace('</head>','<style>'+css+'</style></head>').replace('</form>','<p>Simulação offline • dados fictícios</p><button type="button" id="enviar">Enviar</button> <button type="button" onclick="location.reload()">Reiniciar</button></form>')
    js='\n'.join(get(k) for k in ['beforeSendValidate.js','customizado.js','events/enableFields.js','events/validateForm.js','events/displayFields.js'])
    demo=demo.replace('</body>','<script>\n'+js+'\nvar amostra='+json.dumps(example,ensure_ascii=False)+';\n'+(base/'simular.js').read_text(encoding='utf8')+'</script></body>')
    save(base/'simuladores'/(code+'.html'),'<!doctype html>'+demo.replace(';</script>");',r';<\/script>");'))
    links.append(f'<li>{p["area"]} · <a href="simuladores/{code}.html">{p["nome"]}</a> · <a href="projetos/{name}/fluxo.svg">Diagrama</a></li>')
assert len(tests)==38
save(base/'index.html','<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><style>body{max-width:850px;margin:4% auto;padding:16px;font:16px/2 system-ui;color:#23335a}a{color:#5344af}</style><h1>38 projetos • Eclipse Luna</h1>Simulações locais com dados fictícios. Use Enviar para passar de uma atividade para outra.<ul>'+''.join(links)+'</ul>')
save(base/'casos.json',json.dumps(tests,ensure_ascii=False))
save(base/'grupos.csv','grupo_proposto;grupo_destino;projetos\n'+'\n'.join(k+';;'+','.join(sorted(v)) for k,v in sorted(groups.items())))
pacote('Fluig-Luna-38.zip',items)
for area,names in sets.items():pacote(area+'.zip',{k:v for k,v in items.items() if k.split('/')[0] in names})
print(len(tests),'projetos',len(groups),'grupos',len(sets),'segmentos')

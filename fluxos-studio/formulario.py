import json,re,struct
from pathlib import Path
from html import escape
from diagrama import chave
ESTILO = """/* Estilo dos fluxos do fluig-studio-lab */
.title-form-application{margin:20px 0 8px}
.borderColor{border-color:#d5dfda}
.panel-heading.BkborderColor{background:#123634;border-color:#123634}
.panel-heading.BkborderColor .panel-title{color:#fff;font-weight:600}
#resumo{font-size:16px;font-weight:bold;color:#123634}
"""
def formulario(z,p,code,actions):
    pasta=z.namelist()[0].split('/')[0]
    def read(s):return z.read(pasta+'/'+s)
    original=read('.metadata')
    marker=b'\x00\x00\x00\x01w\x04\x00\x00\x00\x01'
    assert original.count(marker)==1
    name=(code+'.html').encode('ascii')
    meta=original.split(marker)[0]+b'\0\0\0\0w\x04\0\0\0\0xpt'+struct.pack('>H',len(name))+name
    head=read(pasta+'.html').decode().split('</head>')[0]
    head=head.replace('<head>','<head>\n<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">')
    parts=[head+'</head><body><div class="fluig-style-guide"><form name="form" role="form">',
        '<h1 class="title-form-application text-center">'+p['nome']+'</h1>',
        '<p class="text-center">'+p['problema']+'</p><div id="aviso" role="alert"></div>']
    def panel(label):
        parts.append('<section class="panel panel-default borderColor"><div class="panel-heading BkborderColor"><h2 class="panel-title">'+escape(label)+'</h2></div><div class="panel-body"><div class="row">')
    def end():parts.append('</div></div></section>')
    def field(k,label,t='text',opts=None,attrs=''):
        attr=f'id="{k}" name="{k}" class="form-control" {attrs}'
        if opts:control='<select '+attr+'><option value="">Selecione</option>'+''.join(f'<option value="{v}">{l}</option>' for v,l in opts)+'</select>'
        elif t=='area':control='<textarea '+attr+' rows="3" maxlength="1000"></textarea>'
        else:control=f'<input type="{t}" {attr} maxlength="240">'
        parts.append(f'<div class="col-sm-6 form-group"><label for="{k}">{escape(label)}</label>{control}</div>')
    panel('Solicitante')
    for k,l in [('nomeSolicitante','Nome'),('matSolicitante','Usuário Fluig'),('emailSolicitante','E-mail'),('idProcesso','Solicitação')]:field(k,l,attrs='readonly')
    end();panel(p['nome'])
    schema={}
    for f in p['campos']:
        k=chave(f['nome']).replace('e_mail','email');m=f['marca']
        schema[k]=[f['nome'],m,f['opcoes']]
        label=f['nome']+{'$':' (R$)','%':' (0 a 100)'}.get(m,'')
        field(k,label,'text' if m=='$' else f['tipo'],[(v,v) for v in f['opcoes'] or []], 'inputmode="decimal"' if m=='$' else '')
    parts.append('<div class="col-xs-12"><output id="resumo" aria-live="polite"></output></div>')
    end()
    stages=[7,9,10][:len(actions)]
    for state,role,action in zip(stages,p['papeis'],actions):
        panel(role+' • '+action)
        field('decisao_'+str(state),'Decisão',opts=[('aprovar','Aprovar'),('devolver','Devolver para correção'),('recusar','Recusar')])
        field('motivo_'+str(state),'Justificativa de devolução ou recusa','area')
        end()
    parts.append('</form></div></body></html>')
    config='var campos = '+json.dumps(schema,ensure_ascii=False)+', etapas = '+json.dumps(stages)+';\n'
    display=r"""
function displayFields(form, customHTML) {
 var s=Number(getValue("WKNumState")), view=form.getFormMode()=="VIEW";
 if (!view && (s===0 || s===5) && !form.getValue("matSolicitante")) {
  var u=fluigAPI.getUserService().getCurrent();
  form.setValue("nomeSolicitante",u.getFullName());
  form.setValue("matSolicitante",String(getValue("WKUser")));
  form.setValue("emailSolicitante",u.getEmail() || "");
 }
 if (!view && s>5) form.setValue("idProcesso",String(getValue("WKNumProces")));
 customHTML.append("<script>window.etapaAtual="+s+";window.somenteLeitura="+view+";</script>");
}
"""
    enable=config+r"""
function liberar(form,k,on){
 // O terceiro parâmetro protege no servidor o valor do campo bloqueado.
 if(on)form.setEnabled(k,true);else form.setEnabled(k,false,true);
}
function enableFields(form) {
 var s=Number(getValue("WKNumState")),edit=form.getFormMode()!="VIEW";
 form.setEnhancedSecurityHiddenInputs(true);
 var fixos=["nomeSolicitante","emailSolicitante","matSolicitante","idProcesso"];
 for(var j=0;j<fixos.length;j++)liberar(form,fixos[j],false);
 for(var k in campos) liberar(form,k,edit && (s===0||s===5||s===6));
 for(var i=0;i<etapas.length;i++){
  var a=etapas[i];
  liberar(form,"decisao_"+a,edit && s===a);
  liberar(form,"motivo_"+a,edit && s===a);
 }
}
"""
    rules=config+r"""
function conferir(s,ler){
 function v(k){return String(ler(k)||"").replace(/^\s+|\s+$/g,"");}
 function num(k){return Number(v(k).replace(",","."));}
 function data(x){
  var a=/^(\d{4})-(\d\d)-(\d\d)$/.exec(x);
  if(!a)return false;
  var d=new Date(+a[1],+a[2]-1,+a[3]);
  return d.getFullYear()===+a[1] && d.getMonth()===+a[2]-1 && d.getDate()===+a[3];
 }
 if(s===0||s===5||s===6){
  for(var k in campos){
   var f=campos[k],x=v(k),m=f[1],ok=!f[2];
   if(f[2])for(var j=0;j<f[2].length;j++)if(x===f[2][j])ok=true;
   if(!x||x.length>240||!ok||
    (m==="@"&&!data(x))||
    (m==="#"&&!/^[1-9]\d{0,5}$/.test(x))||
    (m==="%"&&(!/^\d{1,3}$/.test(x)||+x>100))||
    (m==="$"&&(!/^\d{1,8}([.,]\d{1,2})?$/.test(x)||num(k)<=0)))return "Confira o campo "+f[0]+".";
  }
  if((campos.fim && v("fim")<v("inicio"))||(campos.validade && (v("validade")<v("analise")||v("validade")<v("ocorrencia"))))return "Confira a ordem das datas.";
  if(campos.retirada && num("retirada")>num("saldo"))return "Saldo insuficiente.";
  if(campos.origem && v("origem").toLowerCase()===v("destino").toLowerCase())return "Origem e destino devem ser diferentes.";
  if(campos.fornecedor_a && v("fornecedor_a").toLowerCase()===v("fornecedor_b").toLowerCase())return "Informe fornecedores diferentes.";
  if(campos.email && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v("email")))return "Confira o e-mail.";
  return "";
 }
 for(var i=0;i<etapas.length;i++)if(etapas[i]===s){
  var d=String(ler("decisao_"+s)||"");
  if(!/^(aprovar|devolver|recusar)$/.test(d))return "Selecione a decisão desta etapa.";
  if(d!=="aprovar"&&!v("motivo_"+s))return "Justifique a devolução ou recusa.";
  if(d==="aprovar"&&campos.unitario_a&&num("unitario_a")===num("unitario_b"))return "Ofertas empatadas. Devolva para revisar a cotação.";
  return "";
 }
 return "Atividade sem regra. Confira o vínculo do formulário.";
}
"""
    aceite=[s for s,r in zip(stages,p['papeis']) if r=='Solicitante']
    segregacao='var doSolicitante='+json.dumps(aceite)+';\n'+(Path(__file__).resolve().parent/'segregacao.js').read_text(encoding='utf8')
    validate=rules+segregacao+r"""
function validateForm(form) {
 if(String(getValue("WKCompletTask"))!=="true")return;
 var s=Number(getValue("WKNumState"));
 var msg=conferir(s,function(k){return form.getValue(k);});
 if(msg)throw msg;
 if(s!==0&&s!==5&&s!==6)impedirAutoaprovacao(form,s);
 if(s===6||s===5||s===0){
  for(var i=0;i<etapas.length;i++){
   form.setValue("decisao_"+etapas[i],"");
   form.setValue("motivo_"+etapas[i],"");
  }
 }
}
"""
    before=rules+r"""
var beforeSendValidate=function(numState,nextState){
 var msg=conferir(Number(window.etapaAtual==null?numState:window.etapaAtual),function(k){
  var e=document.getElementById(k);return e?e.value:"";
 });
 if(msg)throw msg;
 return true;
};
"""
    custom=r"""
document.addEventListener("DOMContentLoaded",function(){
 function val(k){var e=document.getElementById(k);return e?e.value:"";}
 function n(k){return Number(val(k).replace(",","."));}
 function money(x){return "R$ "+x.toFixed(2).replace(".",",");}
 function resumo(){
  var t="";
  if(val("unitario_a")&&val("unitario_b")){
   var a=n("unitario_a"),b=n("unitario_b");
   t=(a===b?"Empate":val(a<b?"fornecedor_a":"fornecedor_b"))+" • "+money(Math.min(a,b)*n("quantidade"));
  }else if(val("adiantamento"))t="Saldo para acerto • "+money(n("adiantamento")-n("gasto"));
  else if(val("saldo"))t="Saldo restante • "+(n("saldo")-n("retirada"));
  else if(val("preco"))t="Total • "+money(n("quantidade")*n("preco"));
  else if(n("meta")>0)t="Atingimento • "+(100*n("realizado")/n("meta")).toFixed(2)+"%";
  document.getElementById("resumo").textContent=t.indexOf("NaN")<0?t:"";
 }
 if(window.etapaAtual===6){
  var aviso=document.getElementById("aviso");aviso.className="alert alert-warning";
  aviso.textContent="Revise os dados e a justificativa da devolução. O reenvio reinicia as aprovações.";
 }
 document.addEventListener("input",resumo);resumo();
});
"""
    files={'.metadata':meta,code+'.html':'\n'.join(parts),'beforeSendValidate.js':before,'customizado.js':custom,'stylesheet.css':ESTILO,'events/displayFields.js':display,'events/enableFields.js':enable,'events/validateForm.js':validate}
    return {k:v if isinstance(v,bytes) else v.encode('utf8') for k,v in files.items()}

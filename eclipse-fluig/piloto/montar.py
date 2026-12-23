from pathlib import Path
import json,zipfile
base=Path(__file__).resolve().parent
project=base/'projetos/Fluig_ferias'
form=project/'forms/ferias'
def save(path,txt): (form/path).write_text(txt.strip()+'\n',encoding='utf8')
head=(form/'ferias.html').read_text(encoding='utf8').split('</head>')[0]
def field(k,label,kind='text',attrs=''):
    tag=f'id="{k}" name="{k}" {attrs}'
    if kind=='select':
        ctrl=f'<select {tag}><option value="">Escolha uma decisão</option><option value="aprovar">Aprovar</option><option value="devolver">Devolver para correção</option><option value="recusar">Recusar</option></select>'
    elif kind=='area':ctrl=f'<textarea {tag} rows="3" maxlength="1000"></textarea>'
    else:ctrl=f'<input type="{kind}" {tag} maxlength="160">'
    return f'<div><label for="{k}">{label}</label>{ctrl}</div>'
def fixed(k,label):return field(k,label,attrs='readonly')
def approval(n,title):
    return f'<section id="bloco_{n}"><h2>{title}</h2><div class="grade">{field("decisao_"+n,"Decisão","select")}{field("motivo_"+n,"Justificativa para devolver ou recusar","area")}</div></section>'
save('ferias.html',head+f"""</head><body><div class="fluig-style-guide"><form name="form" role="form" id="ferias">
<header><span>RECURSOS HUMANOS</span><h1>Solicitação de férias</h1><p id="fase">Planeje o período de afastamento</p></header>
<div id="aviso" role="alert"></div>
<section><h2>Dados do funcionário</h2><div class="grade">
{fixed('nome','Nome completo')}{fixed('email','E-mail')}{fixed('chapa','Chapa')}{fixed('filial','Filial')}{fixed('coligada','Coligada')}{fixed('idProcesso','Solicitação')}
</div></section>
<section><h2>Período solicitado</h2><div class="grade">
{field('inicio','Primeiro dia de férias','date')}{field('fim','Último dia de férias','date')}
</div><p id="duracao" aria-live="polite"></p><div class="grade">
{field('substituto','Substituto')}{field('observacao','Observações (opcional)','area')}</div></section>
{approval('7','Análise do gestor')}{approval('9','Conferência do RH')}
<input type="hidden" name="matSolicitante" id="matSolicitante"><input type="hidden" name="situacaoVinculo" id="situacaoVinculo">
<input type="hidden" name="dias" id="dias"><input type="hidden" name="historicoCorrecoes" id="historicoCorrecoes">
<section id="correcoes"><h2>Devoluções anteriores</h2><pre id="memoria"></pre></section>
<footer>A aprovação deste pedido no Fluig não confirma o lançamento no RM.</footer>
</form></div></body></html>""")
save('stylesheet.css',"""
#ferias{max-width:920px;margin:20px auto;color:#202a47;font:15px/1.5 system-ui,Arial,sans-serif;padding:0 14px}
#ferias header{background:linear-gradient(120deg,#344989,#6f48a8);border-radius:15px;padding:26px 30px;color:white}
#ferias header span{font-weight:700;letter-spacing:2px;font-size:11px;color:#e6e4ff}
#ferias h1{color:white;font-size:29px;margin:9px 0;line-height:1.2;font-weight:650}
#ferias p{margin:6px 0}#ferias section{margin:16px 0;padding:22px;border:1px solid #dddfee;border-radius:12px;background:white}
#ferias h2{font-size:18px;font-weight:650;color:#364580;margin:0 0 18px}
#ferias .grade{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 22px}
#ferias label{display:block;margin:0 0 6px;font-size:14px;font-weight:600}
#ferias input,#ferias textarea,#ferias select{max-width:100%;width:100%;box-sizing:border-box;padding:10px;border:1px solid #adb5cc;border-radius:7px;background:white;font:inherit;color:inherit}
#ferias :is(input,textarea,select):is([readonly],[disabled]){background:#f4f6fb;color:#354262;opacity:1}
#ferias #duracao{color:#206258;background:#edf8f4;margin:18px 0;padding:12px;border-radius:7px}
#ferias #aviso:not(:empty){padding:15px;margin-top:15px;border-radius:8px;background:#fff3d6;color:#704000}
#ferias pre{white-space:pre-wrap;overflow-wrap:anywhere}
#ferias footer{font-size:13px;color:#48536c;padding-bottom:20px}
@media(max-width:620px){#ferias .grade{grid-template-columns:1fr}#ferias section{padding:15px}#ferias header{padding:19px}}
""")
identity=r"""
function feriasIdentificar(){
 var u=fluigAPI.getUserService().getCurrent(),id=String(getValue("WKUser"));
 var dados={matSolicitante:id,nome:String(u.getFullName()||""),email:String(u.getEmail()||""),chapa:"",coligada:"",filial:"",situacaoVinculo:"indisponivel"};
 try{
  var filtro=DatasetFactory.createConstraint("USUARIO_FLUIG",id,id,ConstraintType.MUST);
  var ds=DatasetFactory.getDataset("ds_Ferias_Vinculo",null,[filtro],null);
  if(!ds)return dados;
  if(Number(ds.rowsCount)!==1){dados.situacaoVinculo=Number(ds.rowsCount)>1?"multiplo":"ausente";return dados;}
  function ler(k){return String(ds.getValue(0,k)||"").replace(/^\s+|\s+$/g,"");}
  if(ler("USUARIO_FLUIG")!==id)return dados;
  dados.chapa=ler("CHAPA");dados.coligada=ler("CODCOLIGADA");dados.filial=ler("FILIAL");
  dados.nome=ler("FUNCIONARIO");
  if(dados.chapa&&dados.coligada&&dados.filial&&dados.nome&&dados.email)dados.situacaoVinculo="ok";
  else dados.situacaoVinculo="incompleto";
 }catch(e){dados.situacaoVinculo="indisponivel";}
 return dados;
}
"""
save('events/displayFields.js',identity+"""
function displayFields(form,customHTML){
 var s=Number(getValue("WKNumState")),view=String(form.getFormMode())==="VIEW";
 if(!view&&(s===0||s===5||s===6)){
  var d=feriasIdentificar();
  if(s===6&&String(form.getValue("matSolicitante"))!==d.matSolicitante)form.setValue("situacaoVinculo","divergente");
  else for(var k in d)form.setValue(k,d[k]);
 }
 if(!view&&s>5)form.setValue("idProcesso",String(getValue("WKNumProces")));
 customHTML.append("<script>window.etapaAtual="+s+";window.somenteLeitura="+view+";</script>");
}
""")
save('events/enableFields.js',"""
function enableFields(form){
 form.setEnhancedSecurityHiddenInputs(true);
 var s=Number(getValue("WKNumState")),edit=String(form.getFormMode())!=="VIEW";
 function grupo(keys,ativo){for(var i=0;i<keys.length;i++)if(edit&&ativo)form.setEnabled(keys[i],true);else form.setEnabled(keys[i],false,true);}
 grupo(["inicio","fim","substituto","observacao"],s===0||s===5||s===6);
 grupo(["decisao_7","motivo_7"],s===7);
 grupo(["decisao_9","motivo_9"],s===9);
 grupo(["chapa","filial","nome","email","coligada","idProcesso","matSolicitante","historicoCorrecoes","situacaoVinculo","dias"],false);
}
""")
common=r"""
function feriasData(v){
 var a=/^(\d{4})-(\d\d)-(\d\d)$/.exec(String(v));
 if(!a)return NaN;
 var n=Date.UTC(+a[1],+a[2]-1,+a[3]),d=new Date(n);
 return d.getUTCFullYear()===+a[1]&&d.getUTCMonth()===+a[2]-1&&d.getUTCDate()===+a[3]?n:NaN;
}
function feriasDias(a,b){return (feriasData(b)-feriasData(a))/86400000+1;}
function feriasValidar(s,v){
 if(s===0||s===5||s===6){
  if(v("situacaoVinculo")!=="ok")return "Vínculo não confirmado. Consulte o RH antes do envio.";
  var n=feriasDias(v("inicio"),v("fim"));
  if(!isFinite(n))return "Preencha as duas datas com valores válidos.";
  if(n<1)return "O fim deve ser igual ou posterior ao início.";
  if(!/\S/.test(v("substituto"))||v("substituto").length>160)return "Informe o substituto.";
  if(v("observacao").length>1000)return "Use até 1.000 caracteres nas observações.";
 }else if(s===7||s===9){
  var d=v("decisao_"+s),m=v("motivo_"+s);
  if(!/^(aprovar|recusar|devolver)$/.test(d))return "Selecione uma decisão.";
  if(d!=="aprovar"&&!/\S/.test(m))return "Justifique a devolução ou recusa.";
  if(m.length>1000)return "Use até 1.000 caracteres no parecer.";
 }else return "Atividade não reconhecida.";
 return "";
}
"""
segregacao='var doSolicitante=[];\n'+(base.parents[1]/'fluxos-studio/segregacao.js').read_text(encoding='utf8')
save('events/validateForm.js',identity+common+segregacao+"""
function validateForm(form){
 if(String(getValue("WKCompletTask"))!=="true")return;
 var s=Number(getValue("WKNumState"));
 function v(k){return String(form.getValue(k)||"");}
 var abertura=s===0||s===5||s===6;
 if(abertura){
  var d=feriasIdentificar();
  if(d.situacaoVinculo!=="ok")throw "Não foi possível confirmar um vínculo único. Consulte o RH.";
  for(var key in d)if(v(key)!==d[key])throw "Dados do vínculo divergentes. Reabra o formulário.";
 }
 var erro=feriasValidar(s,v);
 if(erro)throw erro;
 if(abertura){
  form.setValue("dias",String(feriasDias(v("inicio"),v("fim"))));
  if(s===6){
   var origem=v("decisao_9")==="devolver"?9:7;
   var hist=v("historicoCorrecoes")+(origem===7?"Gestor":"RH")+" • "+v("motivo_"+origem)+"\\n";
   form.setValue("historicoCorrecoes",hist);
  }
  form.setValue("decisao_7","");form.setValue("decisao_9","");
  form.setValue("motivo_7","");form.setValue("motivo_9","");
 }else{
  impedirAutoaprovacao(form,s);
  if(s===9&&v("decisao_7")!=="aprovar")throw "A aprovação do gestor está pendente.";
  if(v("decisao_"+s)==="aprovar"&&(v("situacaoVinculo")!=="ok"||!v("chapa")||!v("coligada")||!(feriasDias(v("inicio"),v("fim"))>0)||v("dias")!==String(feriasDias(v("inicio"),v("fim")))))throw "Devolva ao solicitante para revisar o vínculo e o período.";
 }
}
""")
save('beforeSendValidate.js',common+"""
var beforeSendValidate=function(numState,nextState){
 var msg=feriasValidar(Number(window.etapaAtual==null?numState:window.etapaAtual),function(k){
  var el=document.getElementById(k);return el?el.value:"";
 });
 if(msg)throw msg;
 return true;
};
""")
save('customizado.js',"""
;(function(){
 function iniciar(){
  function el(k){return document.getElementById(k);}
  function val(k){return el(k)?el(k).value:"";}
  var s=Number(window.etapaAtual),view=window.somenteLeitura;
  var nomes={0:"Abertura",5:"Abertura",6:"Correção",7:"Análise do gestor",9:"Conferência do RH"};
  el("fase").textContent=view?"Consulta":nomes[s]||"Preparando solicitação";
  var riscos={ausente:"Vínculo não localizado.",multiplo:"Há mais de um vínculo. Confirme a matrícula com o RH.",divergente:"O usuário atual difere do solicitante.",indisponivel:"Consulta de vínculo indisponível.",incompleto:"Cadastro incompleto."};
  var aviso=riscos[val("situacaoVinculo")]||"";
  if(s===6)aviso+=" Revise o pedido. Motivo da devolução: "+(val("decisao_9")==="devolver"?val("motivo_9"):val("motivo_7"));
  el("aviso").textContent=aviso;
  el("correcoes").hidden=!val("historicoCorrecoes");el("memoria").textContent=val("historicoCorrecoes");
  [7,9].forEach(function(n){el("bloco_"+n).hidden=!view&&s!==n&&!val("decisao_"+n);});
  function atualizar(){
   var dias=feriasDias(val("inicio"),val("fim"));
   el("duracao").textContent=!isFinite(dias)?"Escolha o primeiro e o último dia para calcular a duração.":dias<1?"Confira a ordem das datas.":dias+(dias===1?" dia corrido":" dias corridos")+" • inclui as duas datas";
  }
  el("ferias").addEventListener("input",atualizar);atualizar();
 }
 if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",iniciar);else iniciar();
})();
""")

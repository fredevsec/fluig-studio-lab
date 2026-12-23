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
var doSolicitante=[];
// Quem solicitou não aprova o próprio pedido. O solicitante vem do registro do processo no servidor.
// Sem confirmação do registro, a aprovação é bloqueada.
function identidade(x){return String(x==null?"":x).replace(/^\s+|\s+$/g,"").toLowerCase();}
function solicitanteRegistrado(){
 var id=String(getValue("WKNumProces")||""),chave="workflowProcessPK.processInstanceId";
 if(!/^[1-9]\d*$/.test(id))return "";
 var ds=DatasetFactory.getDataset("workflowProcess",null,[DatasetFactory.createConstraint(chave,id,id,ConstraintType.MUST)],null);
 if(!ds||Number(ds.rowsCount)!==1||String(ds.getValue(0,chave))!==id)return "";
 return identidade(ds.getValue(0,"requesterId"));
}
function impedirAutoaprovacao(form,s){
 if(identidade(form.getValue("decisao_"+s))!=="aprovar")return;
 for(var i=0;i<doSolicitante.length;i++)if(doSolicitante[i]===s)return;
 var ator=identidade(getValue("WKUser")),declarado=identidade(form.getValue("matSolicitante")),dono="";
 try{dono=solicitanteRegistrado();}catch(e){dono="";}
 if(!ator||!dono||!declarado)throw "Não foi possível confirmar o solicitante. A aprovação foi bloqueada.";
 if(ator===dono||ator===declarado)throw "Quem solicitou não pode aprovar o próprio pedido.";
}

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
   var hist=v("historicoCorrecoes")+(origem===7?"Gestor":"RH")+" • "+v("motivo_"+origem)+"\n";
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

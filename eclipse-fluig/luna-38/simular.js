var etapaAtual=5,somenteLeitura=false;
function getValue(k){return {WKNumState:etapaAtual,WKNumProces:100,WKCompletTask:true,WKUser:"demo"}[k];}
var fluigAPI={getUserService:function(){return {getCurrent:function(){return {getFullName:function(){return "Pessoa Exemplo";},getEmail:function(){return "teste@example.invalid";}};}};}};
function campo(k){return document.getElementById(k);}
var form={getFormMode:function(){return "MOD";},getValue:function(k){return campo(k).value;},setValue:function(k,v){campo(k).value=v;},setEnabled:function(k,b){campo(k).disabled=!b;}};
function render(){
 displayFields(form,{append:function(){}});
 enableFields(form);
 for(var k in amostra)if(!campo(k).disabled&&!campo(k).value)campo(k).value=amostra[k];
 atualizarPedido();
}
render();
campo("enviar").onclick=function(){
 try{
  beforeSendValidate(etapaAtual);validateForm(form);
  var d=etapaAtual===6||etapaAtual===5?"enviar":form.getValue("decisao_"+etapaAtual);
  etapaAtual=d==="enviar"?7:d==="devolver"?6:d==="recusar"?30:etapas[etapas.indexOf(etapaAtual)+1]||12;
  render();
  if(etapaAtual===12||etapaAtual===30){campo("enviar").hidden=true;campo("fase").textContent=etapaAtual===12?"Aprovado":"Recusado";}
  window.scrollTo(0,0);
 }catch(e){campo("aviso").textContent=String(e);}
};

var tecnicos=[], titulos={"7": "Planejador • Planejar serviço", "9": "Técnico • Confirmar execução", "10": "Solicitante • Aceitar serviço"};
var campos = {"equipamento": ["Equipamento", "", null], "servico": ["Serviço", "", null], "prazo": ["Prazo", "@", null]}, etapas = [7, 9, 10];

function enableFields(form) {
 var s=Number(getValue("WKNumState")),edit=form.getFormMode()!="VIEW";
 var fixos=["nomeSolicitante","emailSolicitante","matSolicitante","idProcesso","historicoCorrecoes"];
 for(var j=0;j<fixos.length;j++)form.setEnabled(fixos[j],false);
 for(var k in campos) form.setEnabled(k,edit && (tecnicos.indexOf(k)>=0?s===7:(s===0||s===5||s===6)));
 for(var i=0;i<etapas.length;i++){
  var a=etapas[i];
  form.setEnabled("decisao_"+a,edit && s===a);
  form.setEnabled("motivo_"+a,edit && s===a);
 }
}

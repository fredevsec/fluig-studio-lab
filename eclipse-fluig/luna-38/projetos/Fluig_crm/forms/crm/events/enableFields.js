var tecnicos=[], titulos={"7": "Vendedor • Qualificar conta", "9": "Gestor comercial • Revisar oportunidade"};
var campos = {"oportunidade": ["Oportunidade", "", null], "conta": ["Conta", "", null], "receita_prevista": ["Receita prevista", "$", null], "proximo_contato": ["Próximo contato", "@", null]}, etapas = [7, 9];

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

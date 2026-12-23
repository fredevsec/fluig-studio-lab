var tecnicos=[], titulos={"7": "Vendedor • Qualificar conta", "9": "Gestor comercial • Revisar oportunidade"};
var campos = {"oportunidade": ["Oportunidade", "", null], "conta": ["Conta", "", null], "receita_prevista": ["Receita prevista", "$", null], "proximo_contato": ["Próximo contato", "@", null]}, etapas = [7, 9];

function liberar(form,k,on){
 // O terceiro parâmetro protege no servidor o valor do campo bloqueado.
 if(on)form.setEnabled(k,true);else form.setEnabled(k,false,true);
}
function enableFields(form) {
 var s=Number(getValue("WKNumState")),edit=form.getFormMode()!="VIEW";
 form.setEnhancedSecurityHiddenInputs(true);
 var fixos=["nomeSolicitante","emailSolicitante","matSolicitante","idProcesso","historicoCorrecoes"];
 for(var j=0;j<fixos.length;j++)liberar(form,fixos[j],false);
 for(var k in campos) liberar(form,k,edit && (tecnicos.indexOf(k)>=0?s===7:(s===0||s===5||s===6)));
 for(var i=0;i<etapas.length;i++){
  var a=etapas[i];
  liberar(form,"decisao_"+a,edit && s===a);
  liberar(form,"motivo_"+a,edit && s===a);
 }
}

var campos = {"requisicao": ["Requisição", "", null], "proposta": ["Proposta", "", null], "total": ["Total", "$", null], "erp": ["ERP", "", ["RM", "Protheus"]]}, etapas = [7, 9, 10];

function enableFields(form) {
 var s=Number(getValue("WKNumState")),edit=form.getFormMode()!="VIEW";
 for(var k in campos) form.setEnabled(k,edit && (s===0||s===5||s===6));
 for(var i=0;i<etapas.length;i++){
  var a=etapas[i];
  form.setEnabled("decisao_"+a,edit && s===a);
  form.setEnabled("motivo_"+a,edit && s===a);
 }
}

var campos = {"nome": ["Nome", "", null], "chapa": ["Chapa", "", null], "email": ["E-mail", "", null], "filial": ["Filial", "", null], "inicio": ["Início", "@", null], "fim": ["Fim", "@", null], "substituto": ["Substituto", "", null]}, etapas = [7, 9];

function enableFields(form) {
 var s=Number(getValue("WKNumState")),edit=form.getFormMode()!="VIEW";
 for(var k in campos) form.setEnabled(k,edit && (s===0||s===5||s===6));
 for(var i=0;i<etapas.length;i++){
  var a=etapas[i];
  form.setEnabled("decisao_"+a,edit && s===a);
  form.setEnabled("motivo_"+a,edit && s===a);
 }
}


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

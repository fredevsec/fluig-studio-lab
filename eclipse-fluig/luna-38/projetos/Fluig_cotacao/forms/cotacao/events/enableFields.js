var tecnicos=["fornecedor_a", "unitario_a", "fornecedor_b", "unitario_b"], titulos={"7": "Comprador • Coletar ofertas", "9": "Analista • Comparar preços"};
var campos = {"item": ["Item", "", null], "quantidade": ["Quantidade", "#", null], "fornecedor_a": ["Fornecedor A", "", null], "unitario_a": ["Unitário A", "$", null], "fornecedor_b": ["Fornecedor B", "", null], "unitario_b": ["Unitário B", "$", null]}, etapas = [7, 9];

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

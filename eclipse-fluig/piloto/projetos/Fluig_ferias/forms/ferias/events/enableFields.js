function enableFields(form){
 var s=Number(getValue("WKNumState")),edit=String(form.getFormMode())!=="VIEW";
 function grupo(keys,ativo){for(var i=0;i<keys.length;i++)form.setEnabled(keys[i],edit&&ativo);}
 grupo(["inicio","fim","substituto","observacao"],s===0||s===5||s===6);
 grupo(["decisao_7","motivo_7"],s===7);
 grupo(["decisao_9","motivo_9"],s===9);
 grupo(["chapa","filial","nome","email","coligada","idProcesso","matSolicitante","historicoCorrecoes","situacaoVinculo","dias"],false);
}

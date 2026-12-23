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

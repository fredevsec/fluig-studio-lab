function feriasIdentificar(){
 var u=fluigAPI.getUserService().getCurrent(),id=String(getValue("WKUser"));
 var dados={matSolicitante:id,nome:String(u.getFullName()||""),email:String(u.getEmail()||""),chapa:"",coligada:"",filial:"",situacaoVinculo:"indisponivel"};
 try{
  var filtro=DatasetFactory.createConstraint("USUARIO_FLUIG",id,id,ConstraintType.MUST);
  var ds=DatasetFactory.getDataset("ds_Ferias_Vinculo",null,[filtro],null);
  if(!ds)return dados;
  if(Number(ds.rowsCount)!==1){dados.situacaoVinculo=Number(ds.rowsCount)>1?"multiplo":"ausente";return dados;}
  function ler(k){return String(ds.getValue(0,k)||"").replace(/^\s+|\s+$/g,"");}
  if(ler("USUARIO_FLUIG")!==id)return dados;
  dados.chapa=ler("CHAPA");dados.coligada=ler("CODCOLIGADA");dados.filial=ler("FILIAL");
  dados.nome=ler("FUNCIONARIO");
  if(dados.chapa&&dados.coligada&&dados.filial&&dados.nome&&dados.email)dados.situacaoVinculo="ok";
  else dados.situacaoVinculo="incompleto";
 }catch(e){dados.situacaoVinculo="indisponivel";}
 return dados;
}

function displayFields(form,customHTML){
 var s=Number(getValue("WKNumState")),view=String(form.getFormMode())==="VIEW";
 if(!view&&(s===0||s===5||s===6)){
  var d=feriasIdentificar();
  if(s===6&&String(form.getValue("matSolicitante"))!==d.matSolicitante)form.setValue("situacaoVinculo","divergente");
  else for(var k in d)form.setValue(k,d[k]);
 }
 if(!view&&s>5)form.setValue("idProcesso",String(getValue("WKNumProces")));
 customHTML.append("<script>window.etapaAtual="+s+";window.somenteLeitura="+view+";</script>");
}

var tecnicos=["fornecedor_a", "unitario_a", "fornecedor_b", "unitario_b"], titulos={"7": "Comprador • Coletar ofertas", "9": "Analista • Comparar preços"};
var campos = {"item": ["Item", "", null], "quantidade": ["Quantidade", "#", null], "fornecedor_a": ["Fornecedor A", "", null], "unitario_a": ["Unitário A", "$", null], "fornecedor_b": ["Fornecedor B", "", null], "unitario_b": ["Unitário B", "$", null]}, etapas = [7, 9];

function conferir(s,ler,todos){
 function v(k){return String(ler(k)||"").replace(/^\s+|\s+$/g,"");}
 function num(k){return Number(v(k).replace(",","."));}
 function data(x){
  var a=/^(\d{4})-(\d\d)-(\d\d)$/.exec(x);
  if(!a)return false;
  var d=new Date(+a[1],+a[2]-1,+a[3]);
  return d.getFullYear()===+a[1] && d.getMonth()===+a[2]-1 && d.getDate()===+a[3];
 }
 if(s===0||s===5||s===6){
  for(var k in campos){
   if(!todos&&tecnicos.indexOf(k)>=0)continue;
   var f=campos[k],x=v(k),m=f[1],ok=!f[2];
   if(f[2])for(var j=0;j<f[2].length;j++)if(x===f[2][j])ok=true;
   if(!x||x.length>240||!ok||
    (m==="@"&&!data(x))||
    (m==="#"&&!/^[1-9]\d{0,5}$/.test(x))||
    (m==="%"&&(!/^\d{1,3}$/.test(x)||+x>100))||
    (m==="$"&&(!/^\d{1,8}([.,]\d{1,2})?$/.test(x)||num(k)<=0)))return "Confira o campo "+f[0]+".";
  }
  if((campos.fim && v("fim")<v("inicio"))||(campos.validade && (todos||!campos.analise) && (v("validade")<v(campos.analise?"analise":"ocorrencia"))))return "Confira a ordem das datas.";
  if(campos.retirada && num("retirada")>num("saldo"))return "Saldo insuficiente.";
  if(campos.origem && v("origem").toLowerCase()===v("destino").toLowerCase())return "Origem e destino devem ser diferentes.";
  if(todos&&campos.fornecedor_a && v("fornecedor_a").toLowerCase()===v("fornecedor_b").toLowerCase())return "Informe fornecedores diferentes.";
  if(campos.email && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v("email")))return "Confira o e-mail.";
  return "";
 }
 for(var i=0;i<etapas.length;i++)if(etapas[i]===s){
  var d=String(ler("decisao_"+s)||"");
  if(!/^(aprovar|devolver|recusar)$/.test(d))return "Selecione a decisão desta etapa.";
  if(d!=="aprovar"&&!v("motivo_"+s))return "Justifique a devolução ou recusa.";
  if(v("motivo_"+s).length>1000)return "Justificativa muito longa.";
  if(d==="aprovar"){
   var erro=conferir(5,ler,true);
   if(erro)return erro;
  }
  if(d==="aprovar"&&campos.unitario_a&&num("unitario_a")===num("unitario_b"))return "Ofertas empatadas. Devolva para revisar a cotação.";
  return "";
 }
 return "Atividade sem regra. Confira o vínculo do formulário.";
}

var doSolicitante=[];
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

function validateForm(form){
 if(String(getValue("WKCompletTask"))!=="true")return;
 var s=Number(getValue("WKNumState")),i,a;
 function v(k){return String(form.getValue(k)||"");}
 var erro=conferir(s,v);
 if(erro)throw erro;
 if(s===0||s===5||s===6){
  if(s===6){
   var history=v("historicoCorrecoes");
   for(i=0;i<etapas.length;i++){
    a=etapas[i];
    if(v("decisao_"+a)==="devolver")history+=titulos[a]+" • "+v("motivo_"+a)+"\n";
   }
   form.setValue("historicoCorrecoes",history);
  }else{
   var u=fluigAPI.getUserService().getCurrent();
   form.setValue("matSolicitante",String(getValue("WKUser")));
   form.setValue("nomeSolicitante",String(u.getFullName()));
   form.setValue("emailSolicitante",String(u.getEmail()||""));
   form.setValue("historicoCorrecoes","");
  }
  for(i=0;i<tecnicos.length;i++)form.setValue(tecnicos[i],"");
  for(i=0;i<etapas.length;i++){
   form.setValue("decisao_"+etapas[i],"");
   form.setValue("motivo_"+etapas[i],"");
  }
 }else{
  for(i=0;i<etapas.length&&etapas[i]!==s;i++){
   if(v("decisao_"+etapas[i])!=="aprovar")throw "Aprovação anterior pendente.";
  }
  impedirAutoaprovacao(form,s);
 }
}
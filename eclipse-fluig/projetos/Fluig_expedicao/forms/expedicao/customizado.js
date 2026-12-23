
document.addEventListener("DOMContentLoaded",function(){
 function val(k){var e=document.getElementById(k);return e?e.value:"";}
 function n(k){return Number(val(k).replace(",","."));}
 function money(x){return "R$ "+x.toFixed(2).replace(".",",");}
 function resumo(){
  var t="";
  if(val("unitario_a")&&val("unitario_b")){
   var a=n("unitario_a"),b=n("unitario_b");
   t=(a===b?"Empate":val(a<b?"fornecedor_a":"fornecedor_b"))+" • "+money(Math.min(a,b)*n("quantidade"));
  }else if(val("adiantamento"))t="Saldo para acerto • "+money(n("adiantamento")-n("gasto"));
  else if(val("saldo"))t="Saldo restante • "+(n("saldo")-n("retirada"));
  else if(val("preco"))t="Total • "+money(n("quantidade")*n("preco"));
  else if(n("meta")>0)t="Atingimento • "+(100*n("realizado")/n("meta")).toFixed(2)+"%";
  document.getElementById("resumo").textContent=t.indexOf("NaN")<0?t:"";
 }
 if(window.etapaAtual===6){
  var aviso=document.getElementById("aviso");aviso.className="alert alert-warning";
  aviso.textContent="Revise os dados e a justificativa da devolução. O reenvio reinicia as aprovações.";
 }
 document.addEventListener("input",resumo);resumo();
});

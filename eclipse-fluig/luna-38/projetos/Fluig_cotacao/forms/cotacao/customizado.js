
;(function(){
 function atualizar(){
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

 var s=window.etapaAtual,view=window.somenteLeitura;
 function el(k){return document.getElementById(k);}
 el("fase").textContent=view?"Consulta":titulos[s]||(s===6?"Correção":"Abertura");
 el("historico").hidden=!val("historicoCorrecoes");
 el("memoria").textContent=val("historicoCorrecoes");
 el("aviso").textContent="";
 if(el("tecnico"))el("tecnico").hidden=!view&&(s===0||s===5);
 etapas.forEach(function(a){
  el("etapa_"+a).hidden=!view&&a!==s&&!val("decisao_"+a);
  if(s===6&&val("decisao_"+a)==="devolver")el("aviso").textContent="Revise o pedido e reenvie para nova análise. "+val("motivo_"+a);
 });
 el("pedido").oninput=resumo;resumo();
 }
 window.atualizarPedido=atualizar;
 if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",atualizar);else atualizar();
})();
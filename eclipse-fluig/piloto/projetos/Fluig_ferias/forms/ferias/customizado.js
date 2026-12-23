;(function(){
 function iniciar(){
  function el(k){return document.getElementById(k);}
  function val(k){return el(k)?el(k).value:"";}
  var s=Number(window.etapaAtual),view=window.somenteLeitura;
  var nomes={0:"Abertura",5:"Abertura",6:"Correção",7:"Análise do gestor",9:"Conferência do RH"};
  el("fase").textContent=view?"Consulta":nomes[s]||"Preparando solicitação";
  var riscos={ausente:"Vínculo não localizado.",multiplo:"Há mais de um vínculo. Confirme a matrícula com o RH.",divergente:"O usuário atual difere do solicitante.",indisponivel:"Consulta de vínculo indisponível.",incompleto:"Cadastro incompleto."};
  var aviso=riscos[val("situacaoVinculo")]||"";
  if(s===6)aviso+=" Revise o pedido. Motivo da devolução: "+(val("decisao_9")==="devolver"?val("motivo_9"):val("motivo_7"));
  el("aviso").textContent=aviso;
  el("correcoes").hidden=!val("historicoCorrecoes");el("memoria").textContent=val("historicoCorrecoes");
  [7,9].forEach(function(n){el("bloco_"+n).hidden=!view&&s!==n&&!val("decisao_"+n);});
  function atualizar(){
   var dias=feriasDias(val("inicio"),val("fim"));
   el("duracao").textContent=!isFinite(dias)?"Escolha o primeiro e o último dia para calcular a duração.":dias<1?"Confira a ordem das datas.":dias+(dias===1?" dia corrido":" dias corridos")+" • inclui as duas datas";
  }
  el("ferias").addEventListener("input",atualizar);atualizar();
 }
 if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",iniciar);else iniciar();
})();

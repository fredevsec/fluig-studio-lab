function feriasData(v){
 var a=/^(\d{4})-(\d\d)-(\d\d)$/.exec(String(v));
 if(!a)return NaN;
 var n=Date.UTC(+a[1],+a[2]-1,+a[3]),d=new Date(n);
 return d.getUTCFullYear()===+a[1]&&d.getUTCMonth()===+a[2]-1&&d.getUTCDate()===+a[3]?n:NaN;
}
function feriasDias(a,b){return (feriasData(b)-feriasData(a))/86400000+1;}
function feriasValidar(s,v){
 if(s===0||s===5||s===6){
  if(v("situacaoVinculo")!=="ok")return "Vínculo não confirmado. Consulte o RH antes do envio.";
  var n=feriasDias(v("inicio"),v("fim"));
  if(!isFinite(n))return "Preencha as duas datas com valores válidos.";
  if(n<1)return "O fim deve ser igual ou posterior ao início.";
  if(!/\S/.test(v("substituto"))||v("substituto").length>160)return "Informe o substituto.";
  if(v("observacao").length>1000)return "Use até 1.000 caracteres nas observações.";
 }else if(s===7||s===9){
  var d=v("decisao_"+s),m=v("motivo_"+s);
  if(!/^(aprovar|recusar|devolver)$/.test(d))return "Selecione uma decisão.";
  if(d!=="aprovar"&&!/\S/.test(m))return "Justifique a devolução ou recusa.";
  if(m.length>1000)return "Use até 1.000 caracteres no parecer.";
 }else return "Atividade não reconhecida.";
 return "";
}

var beforeSendValidate=function(numState,nextState){
 var msg=feriasValidar(Number(window.etapaAtual==null?numState:window.etapaAtual),function(k){
  var el=document.getElementById(k);return el?el.value:"";
 });
 if(msg)throw msg;
 return true;
};

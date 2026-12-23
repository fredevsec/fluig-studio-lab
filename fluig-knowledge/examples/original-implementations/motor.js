"use strict";
function iniciar(p){return {etapa:0,historico:[],dados:{...p.exemplo},resultado:"",status:"Edição"}}
function validar(p,d){
 for(const f of p.campos){
  const v=String(d[f.nome]??"").trim()
  if(!v || v.length>240 || (f.opcoes && !f.opcoes.includes(v)))throw Error("Confira "+f.nome)
  if(f.tipo==="date" && (!/^\d{4}-\d\d-\d\d$/.test(v)||!Number.isFinite(Date.parse(v))||new Date(v).toISOString().slice(0,10)!==v))throw Error("Data inválida")
  if(f.tipo==="number" && !(f.marca==="$"?/^\d{1,8}(\.\d{1,2})?$/.test(v)&&+v>0:f.marca==="%"?/^\d{1,3}$/.test(v)&&+v<=100:/^\d{1,6}$/.test(v)&&+v>0))throw Error("Valor inválido em "+f.nome)
 }
 if(d.Fim<d["Início"]||d.Validade<d["Análise"]||d.Validade<d["Ocorrência"])throw Error("Confira a ordem das datas")
 if(+d.Retirada>+d.Saldo)throw Error("Saldo insuficiente")
 for(const [a,b] of [["Fornecedor A","Fornecedor B"],["Origem","Destino"]])
  if(d[a]&&d[a].trim().toLowerCase()===d[b].trim().toLowerCase())throw Error("Informe valores distintos")
}
function calcular(p,d){
 const cents=v=>BigInt(Math.round(+v*100))
 const moeda=n=>Number(n).toLocaleString("pt-BR",{style:"currency",currency:"BRL",minimumFractionDigits:2})
 const valor=n=>moeda(Number(n)/100)
 if(d.Adiantamento)return "Adiantamento menos gasto • "+valor(cents(d.Adiantamento)-cents(d.Gasto))
 if(d.Retirada)return "Saldo restante • "+(d.Saldo-d.Retirada)
 if(d.Meta)return "Atingimento • "+(100*d.Realizado/d.Meta).toFixed(2)+"%"
 if(d["Unitário A"]){
  const a=cents(d["Unitário A"]),b=cents(d["Unitário B"])
  return (a===b?"Empate":a<b?d["Fornecedor A"]:d["Fornecedor B"])+" • "+valor((a<b?a:b)*BigInt(d.Quantidade))
 }
 if(d["Preço"])return "Total • "+valor(cents(d["Preço"])*BigInt(d.Quantidade))
 return p.saida+(d.ERP?" • "+d.ERP:"")
}
function mover(p,s,acao,d=s.dados,motivo=""){
 if(["Concluído","Recusado"].includes(s.status))throw Error("Já encerrado")
 if(!(s.etapa?["Aprovar","Devolver","Recusar"]:["Enviar"]).includes(acao))throw Error("Ação inválida")
 if(s.etapa)d=s.dados
 validar(p,d)
 if(["Devolver","Recusar"].includes(acao)&&!motivo.trim())throw Error("Registre o motivo")
 const etapa=acao==="Devolver"?0:acao==="Recusar"?s.etapa:s.etapa+1
 const status=acao==="Recusar"?"Recusado":etapa>p.papeis.length?"Concluído":etapa?"Em análise":"Edição"
 return {etapa,status,dados:{...d},resultado:status==="Concluído"?calcular(p,d):"",
 historico:[...s.historico,(p.papeis[s.etapa-1]||"Solicitante")+" · "+acao+(motivo?" · "+motivo:"")]}
}
if(typeof module!=="undefined")module.exports={iniciar,mover,validar,calcular}

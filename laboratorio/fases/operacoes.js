// Apenas laboratório. Sem rede, credenciais ou estado persistente.
function movimento(tarefa, ator, destino, sequencia){
 if(!ator || !ator.id || !ator.empresa || ator.empresa!==tarefa.empresa || ator.id!==tarefa.responsavel ||
    !ator.podeMover || ator.id===tarefa.solicitante)throw Error('NEGADO')
 if(sequencia!==tarefa.sequencia || !tarefa.destinos.includes(destino))throw Error('RELER')
 return {movementSequence:sequencia,assignee:ator.id,targetState:destino,asManager:false}
}
function sincronizar(cache,lote,empresa){
 const next=new Map(cache)
 for(const r of lote){
  if(!empresa || r.empresa!==empresa || !r.codigo || !Number.isSafeInteger(r.rev) || r.rev<1)throw Error('INVALIDO')
  const k=JSON.stringify([empresa,r.codigo]), old=next.get(k)
  if(!old || r.rev>old.rev)next.set(k,r.excluido?{rev:r.rev,excluido:true}:{rev:r.rev,nome:r.nome})
 }
 return next
}
function conciliador(erp){
 const livro=new Map()
 return function registrar(ctx,p){
  if(!ctx.empresa || !ctx.autorizado || ctx.empresa!==p.empresa || !p.solicitacao || !p.operacao || !p.revisao || !p.resumo)throw Error('NEGADO')
  const chave=JSON.stringify([ctx.empresa,p.operacao,p.solicitacao,p.revisao])
  const antigo=livro.get(chave)
  if(antigo && antigo.resumo!==p.resumo)throw Error('CONFLITO')
  if(antigo && antigo.id)return antigo.id
  if(!antigo){
   livro.set(chave,{resumo:p.resumo})
   try{erp.enviar(chave,p)}catch(e){return 'PENDENTE'}
  }
  let r
  try{r=erp.consultar(chave)}catch(e){return 'PENDENTE'}
  if(!Array.isArray(r)||r.length!==1||!r[0]||r[0].empresa!==ctx.empresa||r[0].resumo!==p.resumo||r[0].chave!==chave||!r[0].id)return 'PENDENTE'
  livro.get(chave).id=r[0].id
  return r[0].id
 }
}
function registro(correlacao,resultado){
 if(!/^REQ-[0-9]{1,8}$/.test(correlacao)||!['OK','NEGADO','PENDENTE'].includes(resultado))throw Error('INVALIDO')
 return {correlacao,resultado}
}
module.exports={movimento,sincronizar,conciliador,registro}

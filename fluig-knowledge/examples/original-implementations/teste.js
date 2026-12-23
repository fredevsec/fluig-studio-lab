const assert=require("node:assert/strict"),ps=require("./catalogo"),{mover,iniciar,validar,calcular}=require("./motor")
assert.equal(ps.length,39)
assert.equal(new Set(ps.map(p=>p.categoria)).size,12)
for(const p of ps){
 assert.deepEqual(p,require("./"+p.id+"/projeto.json"))
 const s=iniciar(p),a=mover(p,s,"Enviar")
 for(const f of p.campos)assert.throws(()=>validar(p,{...s.dados,[f.nome]:""}))
 assert.throws(()=>mover(p,a,"Devolver"))
 assert.throws(()=>mover(p,a,"Recusar"))
 const r=mover(p,a,"Recusar",null,"Teste")
 assert.equal(r.status,"Recusado");assert.equal(r.resultado,"")
 assert.throws(()=>mover(p,r,"Aprovar"))
 let t=mover(p,a,"Devolver",null,"Ajustar")
 assert.deepEqual(t.dados,s.dados)
 t=mover(p,t,"Enviar")
 for(const role of p.papeis)t=mover(p,t,"Aprovar",{})
 assert.equal(t.status,"Concluído");assert.ok(t.resultado)
 assert.throws(()=>mover(p,t,"Aprovar"))
 const d=s.dados
 if(d.Retirada)assert.throws(()=>validar(p,{...d,Retirada:"31"}))
 if(d.Fim)assert.throws(()=>validar(p,{...d,Fim:"2026-12-31"}))
 if(d.Validade)assert.throws(()=>validar(p,{...d,Validade:"2026-12-31"}))
 if(d["Unitário A"]){
 assert.match(t.resultado,/Fornecedor A.*32,00/)
 assert.match(calcular(p,{...d,"Unitário A":"10.00","Unitário B":"10"}),/Empate/)
 assert.throws(()=>validar(p,{...d,"Fornecedor A":d["Fornecedor B"]}))
 }
}
console.log(ps.length,"fluxos OK")


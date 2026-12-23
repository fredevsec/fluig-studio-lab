const fs=require('fs'),assert=require('assert/strict'),{chromium}=require('playwright'),{pathToFileURL}=require('url'),path=require('path')
const casos=require('./casos.json')
;(async()=>{
 const browser=await chromium.launch({channel:"chrome"})
 try{
 const p=await browser.newPage({offline:true})
 const errors=[]
 p.on('pageerror',e=>errors.push(String(e)))
 for(const test of casos){
 console.log(test.code)
 await p.goto(pathToFileURL(path.join(__dirname,'simuladores',test.code+'.html')).href)
 for(const width of [390,1280]){
 await p.setViewportSize({width,height:900})
 assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
 }
 const result=await p.evaluate(t=>{
 const check=(ok,k)=>{if(!ok)throw Error(t.code+' '+k+' estado '+etapaAtual)}
 const reject=()=>{try{validateForm(form)}catch(e){return true}return false}
 const send=()=>campo("enviar").click()
 const choose=d=>form.setValue("decisao_"+etapaAtual,d)
 check(form.getValue('matSolicitante')==='demo','solicitante')
 for(const k in t.example){
 check(campo(k).disabled===t.assigned.includes(k),k)
 if(!campo(k).disabled){
 const v=form.getValue(k);form.setValue(k,'');check(reject(),k);form.setValue(k,v)
 }}
 const original=window.getValue
 window.getValue=k=>k==='WKCompletTask'?false:original(k)
 const first=Object.keys(t.example)[0],v=form.getValue(first)
 form.setValue(first,'');check(!reject(),'rascunho');form.setValue(first,v)
 window.getValue=original
 send()
 for(const [i,n] of t.stages.entries()){
 check(etapaAtual===n,'avanço '+campo('aviso').textContent)
 for(const k in t.example)check(campo(k).disabled===!(n===7&&t.assigned.includes(k)),k)
 check(reject(),'sem decisão')
 if(i){
 form.setValue('decisao_7','');choose('aprovar');check(reject(),'ordem');form.setValue('decisao_7','aprovar')
 }
 choose('devolver');check(reject(),'sem motivo')
 form.setValue('motivo_'+n,'Corrigir '+n);send()
 check(etapaAtual===6,'devolução');send()
 check(form.getValue('historicoCorrecoes').includes('Corrigir '+n),'histórico')
 for(const a of t.stages)check(!form.getValue('decisao_'+a),'limpeza')
 for(let j=0;j<=i;j++){choose('aprovar');send()}
 }
 check(etapaAtual===12,'fim')
 return true
 },test)
 assert(result)
 await p.reload()
 assert(await p.evaluate(()=>{
 campo("enviar").click();campo("decisao_7").value='recusar';campo('motivo_7').value='Teste';campo("enviar").click();return etapaAtual===30
 }))
 assert.deepEqual(errors,[])
 }
 console.log('OK',casos.length)
 }finally{await browser.close()}
})()

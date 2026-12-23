const fs=require('fs'),vm=require('vm'),assert=require('assert/strict'),path=require('path'),{pathToFileURL}=require('url')
const root=path.join(__dirname,'projetos/Fluig_ferias/forms/ferias')
const read=k=>fs.readFileSync(path.join(root,k),'utf8')
const pessoa={USUARIO_FLUIG:'demo',FUNCIONARIO:'Pessoa Exemplo',CHAPA:'00007',CODCOLIGADA:'01',FILIAL:'02'}
let state=5,mode='ADD',rows=[pessoa],complete=true,values={},enabled={}
const form={getValue:k=>values[k]||'',setValue:(k,v)=>values[k]=v,setEnabled:(k,v)=>enabled[k]=v,getFormMode:()=>mode,setEnhancedSecurityHiddenInputs:()=>{}}
const c={getValue:k=>({WKNumState:state,WKUser:state>6?'gestor':'demo',WKCompletTask:complete,WKNumProces:123})[k],
 fluigAPI:{getUserService:()=>({getCurrent:()=>({getFullName:()=>'Exemplo',getEmail:()=>'teste@example.invalid'})})},ConstraintType:{MUST:1},
 DatasetFactory:{createConstraint:(...a)=>a,getDataset:(name,fields,filters)=>{
 if(name==='workflowProcess')return {rowsCount:1,getValue:(i,k)=>k==='requesterId'?'demo':filters[0][1]}
 assert.equal(name,'ds_Ferias_Vinculo');assert.equal(filters[0][1],'demo')
 if(rows===null)throw Error('offline')
 return {rowsCount:rows.length,getValue:(i,k)=>rows[i][k]}
 }}}
vm.createContext(c)
for(const f of ['displayFields','enableFields','validateForm'])vm.runInContext(read('events/'+f+'.js'),c)
function display(){c.displayFields(form,{append:()=>{}});c.enableFields(form)}
function submit(){c.validateForm(form)}
for(rows of [null,[],[pessoa,pessoa],[{...pessoa,USUARIO_FLUIG:'outro'}],[{...pessoa,CHAPA:''}]]){
 display();assert.notEqual(values.situacaoVinculo,'ok')
 complete=false;submit();complete=true;assert.throws(submit)
}
rows=[pessoa];display()
assert.equal(values.chapa,'00007');assert.equal(enabled.chapa,false)
const initial={...values}
values.chapa='123';assert.throws(submit);display()
Object.assign(values,{inicio:'2028-02-29',fim:'2028-03-01',substituto:'Equipe'})
submit();assert.equal(values.dias,'2')
for(const fim of ['2028-02-28','2028-02-30','']){values.fim=fim;assert.throws(submit)}
values.fim=values.inicio;submit();assert.equal(values.dias,'1')
mode='MOD';state=7;display();assert.equal(enabled.inicio,false)
values.decisao_7='devolver';assert.throws(submit);values.motivo_7='Rever período';submit()
state=6;display();submit();assert.match(values.historicoCorrecoes,/Rever período/);assert.equal(values.decisao_7,'')
state=9;values.decisao_9='aprovar';assert.throws(submit)
state=7;values.decisao_7='aprovar';submit()
state=9;display();submit()
values.decisao_9='recusar';assert.throws(submit);values.motivo_9='Sem cobertura';submit()
values.decisao_9='devolver';submit();state=6;display();submit();assert.match(values.historicoCorrecoes,/Sem cobertura/)
mode='VIEW';display();assert.ok(!Object.values(enabled).some(Boolean))
console.log('Eventos e vínculo OK')
const file=path.join(__dirname,'Simular-Ferias.html')
const demo=read('ferias.html').replace(/<script[\s\S]*?<\/script>|<link[^>]+>/g,'').replace('</head>','<style>'+read('stylesheet.css')+'</style></head>').replace('</form>', '<p><button type="button" id="enviar" style="background:#354580;color:white;border:0;border-radius:8px;padding:14px;font-size:16px">Enviar</button> <button type="button" onclick="location.reload()">Reiniciar</button></p></form>')
fs.writeFileSync(file,demo.replace('<body>', '<body style="background:#f5f6fb"><div style="text-align:center;font:14px system-ui">SIMULAÇÃO LOCAL • Dados fictícios • Sem integração com o RM</div>').replace('</body>', '<script>'+read('beforeSendValidate.js')+'\n'+
 'var values='+JSON.stringify(initial)+',state=5;'+
 read('events/enableFields.js')+'\n'+
 "function getValue(){return state}\nvar byId=function(k){return document.getElementById(k)}\nvar form={getFormMode:function(){return \"MOD\"},setEnhancedSecurityHiddenInputs:function(){},setEnabled:function(k,v){byId(k).disabled=!v}}\nObject.keys(values).forEach(function(k){byId(k).value=values[k]})\nfunction refresh(){\n window.etapaAtual=state;enableFields(form)\n byId(\"fase\").textContent=({5:\"Abertura\",6:\"Correção\",7:\"Análise do gestor\",9:\"Conferência do RH\"})[state]||\"Simulação encerrada\"\n ;[7,9].forEach(function(n){byId(\"bloco_\"+n).hidden=state!==n&&!byId(\"decisao_\"+n).value})\n byId(\"aviso\").textContent=state===6?\"Corrija os dados e reenvie.\":state===12?\"Aprovado no simulador. Nenhuma gravação no RM.\":state===30?\"Pedido recusado.\":\"\"\n byId(\"enviar\").hidden=state>=12\n}\nrefresh()\nbyId(\"enviar\").onclick=function(){\n try{beforeSendValidate(state)}catch(e){byId(\"aviso\").textContent=String(e);return}\n if(state===5||state===6){\n if(state===6){\n var n=byId(\"decisao_9\").value===\"devolver\"?9:7\n byId(\"memoria\").textContent+=byId(\"motivo_\"+n).value+\"\\n\";byId(\"correcoes\").hidden=false\n ;[7,9].forEach(function(i){byId(\"decisao_\"+i).value=\"\";byId(\"motivo_\"+i).value=\"\"})\n }\n state=7\n }else{var d=byId(\"decisao_\"+state).value;state=d===\"devolver\"?6:d===\"recusar\"?30:state===7?9:12}\n refresh();window.scrollTo(0,0)\n}\n"+'\n'+read('customizado.js')+'</script></body>'))

;(async()=>{
 const b=await require('playwright').chromium.launch({channel:'chrome'})
 try{
 const p=await b.newPage({offline:true})
 const errors=[];p.on('pageerror',e=>errors.push(e.message))
 for(const width of [390,1280]){
 await p.setViewportSize({width,height:920})
 await p.goto(pathToFileURL(file).href)
 assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
 await p.fill('#inicio','2028-02-29');await p.fill('#fim','2028-03-01');await p.fill('#substituto','Equipe')
 assert.match(await p.textContent('#duracao'),/2 dias/)
 await p.click('#enviar')
 await p.selectOption('#decisao_7','devolver');await p.fill('#motivo_7','Revisar');await p.click('#enviar')
 await p.click('#enviar')
 for(const n of [7,9]){await p.selectOption('#decisao_'+n,'aprovar');await p.click('#enviar')}
 assert.match(await p.textContent('#aviso'),/Aprovado/)
 }
 assert.deepEqual(errors,[]);console.log('Chrome offline OK')
 }finally{await b.close()}
})()

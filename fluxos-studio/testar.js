const vm=require('node:vm'),assert=require('node:assert/strict')
const tests=JSON.parse(require('fs').readFileSync(0,'utf8'))
for(const t of tests){
 let state=0,complete=true,values={...t.exemplo},enabled={}
 const form={getFormMode:()=>'MOD',getValue:k=>values[k]||'',setValue:(k,v)=>values[k]=v,setEnabled:(k,b)=>enabled[k]=b,setEnhancedSecurityHiddenInputs:()=>{}}
 const ctx={getValue:k=>({WKNumState:state,WKUser:state>6?'aprovador':'teste',WKCompletTask:complete,WKNumProces:1})[k],
 fluigAPI:{getUserService:()=>({getCurrent:()=>({getFullName:()=>'Teste',getEmail:()=>'teste@example.invalid'})})},
 DatasetFactory:{createConstraint:(...a)=>a,getDataset:(n,f,c)=>({rowsCount:1,getValue:(i,k)=>k==='requesterId'?'teste':c[0][1]})},ConstraintType:{MUST:1},
 document:{getElementById:k=>({value:form.getValue(k)})},window:{}}
 vm.createContext(ctx)
 for(const [file,script] of Object.entries(t.scripts)){
 const js=new vm.Script(script,{filename:t.code+'/'+file})
 if(file!=='customizado.js')js.runInContext(ctx)
 }
 const validate=()=>ctx.validateForm(form)
 const browser=()=>ctx.beforeSendValidate(state)
 ctx.displayFields(form,{append:()=>{}})
 assert.equal(values.matSolicitante,'teste')
 for(state of [0,5,6]){
 ctx.enableFields(form);validate();browser()
 for(const [k,v] of Object.entries(t.exemplo)){
 assert.equal(enabled[k],true)
 values[k]='';assert.throws(validate);assert.throws(browser)
 complete=false;validate();complete=true;values[k]=v
 }}
 for(const [i,a] of ctx.etapas.entries()){
 state=a;ctx.enableFields(form)
 const d='decisao_'+a,m='motivo_'+a
 assert.equal(enabled[d],true)
 for(const k in t.exemplo)assert.equal(enabled[k],false)
 values[d]='';assert.throws(validate)
 for(const v of ['devolver','recusar','aprovar']){
 values[d]=v;values[m]=''
 if(v!=='aprovar'){assert.throws(validate);assert.throws(browser);values[m]='Revisar'}
 validate();browser()
 const dest=v==='devolver'?'task6':v==='recusar'?'endcancel'+(30+i):ctx.etapas[i+1]?'task'+ctx.etapas[i+1]:'endevent12'
 assert.equal(t.routes[d][v],dest)
 }}
 state=6;validate()
 for(const k in t.routes)assert.equal(values[k],'')
 if(values.retirada){values.retirada='999999';assert.throws(validate)}
 if(values.fim){values.fim='2024-02-30';assert.throws(validate)}
 if(values.unitario_a){values.unitario_a=values.unitario_b;state=7;values.decisao_7='aprovar';assert.throws(validate)}
}
console.log('Validações, edição e rotas OK',tests.length)

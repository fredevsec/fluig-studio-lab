// Casos que o servidor deve recusar, em todas as cópias dos formulários.
// O formulário simulado aplica a proteção documentada: valor postado em campo protegido é descartado.
const fs=require('fs'),vm=require('vm'),path=require('path'),assert=require('assert/strict'),test=require('node:test')
const casos=Object.fromEntries(require('./luna-38/casos.json').map(c=>[c.code,c.example]))
casos.ferias={inicio:'2028-02-01',fim:'2028-02-10',substituto:'Equipe'}
const extras={chapa:'1',filial:'1',coligada:'1',nome:'Exemplo',email:'teste@example.invalid',situacaoVinculo:'ok',dias:'10'}
const alvos=['projetos','luna-38/projetos','piloto/projetos'].flatMap(p=>fs.readdirSync(path.join(__dirname,p),{withFileTypes:true}).filter(d=>d.isDirectory()).map(d=>[p,d.name]))
function abrir(base,nome,gravado,estado,usuario,registro){
 const code=nome.slice(6),dir=path.join(__dirname,base,nome,'forms',code,'events'),protegido=new Set(),valores={...gravado}
 let oculto=false
 const form={getFormMode:()=>'MOD',getValue:k=>valores[k]||'',setValue:(k,v)=>{valores[k]=v},setEnhancedSecurityHiddenInputs:v=>{oculto=v},
  setEnabled:(k,on,protege)=>{if(!on&&protege===true)protegido.add(k);else protegido.delete(k)}}
 const ctx=vm.createContext({ConstraintType:{MUST:1},getValue:k=>({WKNumState:estado,WKUser:usuario,WKCompletTask:'true',WKNumProces:123})[k],
  fluigAPI:{getUserService:()=>({getCurrent:()=>({getFullName:()=>'Exemplo',getEmail:()=>'teste@example.invalid'})})},
  DatasetFactory:{createConstraint:(k,v)=>[k,v],getDataset:(n,f,c)=>{assert.equal(n,'workflowProcess');return registro(c[0][1])}}})
 for(const f of ['enableFields','validateForm'])vm.runInContext(fs.readFileSync(path.join(dir,f+'.js'),'utf8'),ctx)
 ctx.enableFields(form)
 return {ctx,valores,protegido,oculto:()=>oculto,postar(d){for(const k in d)if(!protegido.has(k))valores[k]=d[k]},enviar:()=>ctx.validateForm(form)}
}
const dono=id=>n=>({rowsCount:1,getValue:(i,k)=>k==='requesterId'?id:n})
const recusa=(f,r)=>assert.throws(f,e=>r.test(String(e)))
test('todas as cópias foram encontradas',()=>assert.equal(alvos.length,78))
for(const [base,nome] of alvos)test(base+'/'+nome,()=>{
 const code=nome.slice(6),dados={...(base==='piloto/projetos'?extras:{}),...casos[code],matSolicitante:'ana'}
 if(code==='ferias'&&base==='projetos')Object.assign(dados,JSON.parse(JSON.stringify(amostraFerias())))
 const texto=fs.readFileSync(path.join(__dirname,base,nome,'forms',code,'events/validateForm.js'),'utf8')
 const etapas=base==='piloto/projetos'?[7,9]:JSON.parse(/etapas = (\[[^\]]*\])/.exec(texto)[1]),aceite=JSON.parse(/doSolicitante=(\[[^\]]*\])/.exec(texto)[1])
 const tecnicos=JSON.parse((/tecnicos=(\[[^\]]*\])/.exec(texto)||[0,'[]'])[1])
 for(const s of etapas){
  const antes={...dados};for(const e of etapas)if(e<s)antes['decisao_'+e]='aprovar'
  const nova=(u,r=dono('ana'),g=antes)=>{const f=abrir(base,nome,g,s,u,r);f.postar({['decisao_'+s]:'aprovar'});return f}
  nova('bia').enviar()
  if(aceite.includes(s))nova('ana').enviar()
  else{
   recusa(nova('ana').enviar,/próprio pedido/)
   recusa(nova(' ANA ').enviar,/próprio pedido/)
   // Campo gravado com outro nome não engana a conferência pelo registro.
   recusa(nova('ana',dono('ana'),{...antes,matSolicitante:'outro'}).enviar,/próprio pedido/)
   for(const r of [()=>null,()=>{throw Error('fora')},()=>({rowsCount:0}),()=>({rowsCount:2,getValue:()=>'x'}),()=>({rowsCount:1,getValue:(i,k)=>k==='requesterId'?'ana':'999'}),dono('')])
    recusa(nova('bia',r).enviar,/confirmar o solicitante/)
   const devolve=nova('ana');devolve.postar({['decisao_'+s]:'devolver',['motivo_'+s]:'Revisar'});devolve.enviar()
  }
  // Decisão disfarçada com espaço, quebra de linha ou maiúscula não passa.
  for(const d of [' aprovar ','aprovar\n','\u00a0aprovar','APROVAR'])for(const u of ['ana','bia']){
   const x=nova(u);x.postar({['decisao_'+s]:d});assert.throws(x.enviar)
  }
  // Troca de valores já analisados, da decisão anterior e da identidade.
  const f=nova('bia'),livres=s===7?tecnicos:[]
  assert.equal(f.oculto(),true)
  const alvo=[...Object.keys(dados).filter(k=>!livres.includes(k)),...etapas.filter(e=>e!==s).flatMap(e=>['decisao_'+e,'motivo_'+e])]
  const original={...f.valores}
  f.postar(Object.fromEntries(alvo.map(k=>[k,'ADULTERADO'])))
  assert.deepEqual(f.valores,original);f.enviar()
 }
 // Fora da etapa, a decisão postada na abertura ou na correção é descartada.
 for(const s of [5,6]){
  const f=abrir(base,nome,dados,s,'ana',dono('ana')),antes={...f.valores}
  f.postar(Object.fromEntries(etapas.map(e=>['decisao_'+e,'aprovar'])))
  assert.deepEqual(f.valores,antes)
 }
})
function amostraFerias(){
 const p=JSON.parse(fs.readFileSync(path.join(__dirname,'../fluig-knowledge/examples/original-implementations/rh/ferias/projeto.json'),'utf8'))
 return Object.fromEntries(Object.entries(p.exemplo).map(([k,v])=>[k.normalize('NFKD').replace(/[^\x00-\x7f]/g,'').toLowerCase().replace(/[^a-z0-9]+/g,'_').replace('e_mail','email'),v]))
}

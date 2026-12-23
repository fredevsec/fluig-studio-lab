const a=require('node:assert/strict'),vm=require('node:vm'),fs=require('fs')
const {movimento,sincronizar,conciliador,registro}=require('./operacoes')
const user={empresa:'01',id:'gestor',podeMover:true,consultar:true,autorizado:true}
const t={empresa:'01',solicitante:'autor',responsavel:'gestor',sequencia:4,destinos:[9]}
a.equal(movimento(t,user,9,4).asManager,false)
a.throws(()=>movimento(t,user,9,3),/RELER/)
a.throws(()=>movimento(t,user,8,4),/RELER/)
for(const u of [{empresa:'02'},{podeMover:false},{id:'outro'}])a.throws(()=>movimento(t,{...user,...u},9,4),/NEGADO/)
a.throws(()=>movimento({...t,solicitante:'gestor'},user,9,4),/NEGADO/)
const rows=['001','002','003'].map(CODIGO=>({CODIGO,EMPRESA:'01',DESCRICAO:'Teste',segredo:'omitido'}))
const ctx={contextoServidor:()=>user,DatasetBuilder:{newDataset:()=>({columns:[],rows:[],addColumn(x){this.columns.push(x)},addRow(x){this.rows.push(Array.from(x))}})},
consultaOrdenada:(e,f,n)=>rows.filter(r=>r.EMPRESA===e&&r.CODIGO>(f.APOS||'')&&(!f.CODIGO||r.CODIGO===f.CODIGO)).slice(0,n)}
vm.runInNewContext(fs.readFileSync(__dirname+'/dataset.js','utf8'),ctx)
const query=f=>ctx.createDataset(null,Object.entries(f).map(([fieldName,v])=>({fieldName,initialValue:v,finalValue:v})),null)
a.deepEqual(query({APOS:'001',LIMITE:'1'}).rows,[['01','002','Teste']])
a.deepEqual(query({CODIGO:'004'}).rows,[])
a.throws(()=>query({EMPRESA:'02'}),/FILTRO/)
a.throws(()=>query({LIMITE:'51'}),/LIMITE/)
ctx.consultaOrdenada=()=>null
a.throws(()=>query({}),/INDISPONIVEL/)
ctx.consultaOrdenada=()=>[{...rows[0],EMPRESA:'02'}]
a.throws(()=>query({}),/RESPOSTA/)
ctx.contextoServidor=()=>null
a.throws(()=>query({}),/NEGADO/)
const r={empresa:'01',codigo:'007',rev:1,nome:'Exemplo'}
const cache=sincronizar(new Map(),[r,{...r,rev:2,excluido:true},r],'01')
a.deepEqual([...cache.values()],[{rev:2,excluido:true}])
a.throws(()=>sincronizar(cache,[r],'02'))
let calls=0,result=[]
const salvar=conciliador({enviar(chave,p){calls++;result=[{...p,chave,id:'001'}];throw Error('timeout')},consultar(){return result}})
const p={empresa:'01',operacao:'pedido',solicitacao:'10',revisao:1,resumo:'conteudo A'}
a.equal(salvar(user,p),'PENDENTE')
result.push(result[0]);a.equal(salvar(user,p),'PENDENTE');result.pop()
a.equal(salvar(user,p),'001');a.equal(salvar(user,p),'001')
a.throws(()=>salvar(user,{...p,resumo:'alterado'}),/CONFLITO/)
a.throws(()=>salvar({...user,autorizado:false},p),/NEGADO/)
a.equal(calls,1)
a.deepEqual(registro('REQ-1','OK',p),{correlacao:'REQ-1',resultado:'OK'})
a.throws(()=>registro('REQ-2','texto livre'))
console.log('OK movimento, escopo, paginação, sincronização, conciliação e logs')

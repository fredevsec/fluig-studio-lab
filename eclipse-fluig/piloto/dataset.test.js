const assert=require('assert/strict'),vm=require('vm'),fs=require('fs')
const c={getValue:()=>'demo',ConstraintType:{MUST:1},DatasetBuilder:{newDataset:()=>({columns:[],rows:[],addColumn(x){this.columns.push(x)},addRow(x){this.rows.push(x)}})}}
let calls=0
c.DatasetFactory={createConstraint:(fieldName,initialValue,finalValue)=>({fieldName,initialValue,finalValue}),getDataset:(name,fields,filters)=>{
 calls++;assert.equal(name,'ds_ERP_Vinculo_Exemplo');assert.equal(filters[1].initialValue,'0007')
 return {rowsCount:3,getValue:(i,k)=>({CODCOLIGADA:i===2?'2':'1',CHAPA:i===1?'7777':'0007',FUNCIONARIO:'Teste',FILIAL:'04'})[k]}
}}
vm.runInNewContext(fs.readFileSync(__dirname+'/projetos/Fluig_ferias/datasets/ds_Ferias_Vinculo.js','utf8'),c)
const query=id=>c.createDataset(null,[c.DatasetFactory.createConstraint('USUARIO_FLUIG',id,id)],null)
assert.equal(query('demo').rows.length,0)
c.vinculosConfirmados=()=>[{coligada:'1',chapa:'0007'}]
assert.equal(query('outro').rows.length,0);assert.equal(calls,0)
assert.deepEqual(Array.from(query('demo').rows[0]),['demo','Teste','0007','1','04'])
assert.equal(query('demo').rows.length,1)
console.log('Filtro de vínculo e coligada OK')

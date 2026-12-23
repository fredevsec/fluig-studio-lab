const {chromium}=require('playwright'), {pathToFileURL}=require('url'), path=require('path'),assert=require('assert/strict')
const root=path.resolve(__dirname,'../examples/original-implementations')
;(async()=>{
const browser=await chromium.launch({channel:"chrome",headless:true})
try{
 const page=await browser.newPage({offline:true})
 page.setDefaultTimeout(3000)
 const erros=[]
 page.on('pageerror',e=>erros.push(e.message))
 for(const [i,p] of require(root+'/catalogo.js').entries()){
 await page.setViewportSize({width:i%2?390:1280,height:800})
 await page.goto(pathToFileURL(root+'/index.html').href+'#'+p.id)
 await page.getByRole('heading',{name:p.nome,exact:true}).waitFor()
 assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
 for(const a of ["Enviar",...p.papeis.map(()=>"Aprovar")])await page.getByRole('button',{name:a,exact:true}).click()
 assert.match(await page.locator('#tag').textContent(),/Concluído/)
 }
 await page.goto(pathToFileURL(root+'/index.html').href+'#compras/solicitacao-de-compras')
 await page.locator('[name=Produto]').fill('Caderno')
 await page.locator('[name=Quantidade]').fill('7')
 async function concluir(n){
 await page.getByText('Enviar',{exact:true}).click()
 for(let j=0;j<n;j++)await page.getByText('Aprovar',{exact:true}).click()
 }
 await concluir(2)
 await page.getByText('Continuar para cotação').click()
 assert.equal(await page.locator('[name=Item]').inputValue(),'Caderno')
 await concluir(2)
 await page.getByText('Continuar para aprovação').click()
 assert.equal(await page.locator('[name=Total]').inputValue(),'56.00')
 await concluir(3)
 assert.match(await page.locator('#preview').textContent(),/RM/)
 assert.deepEqual(erros,[])
 console.log("39 telas OK")
}finally{await browser.close()}
})()

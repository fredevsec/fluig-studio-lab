// Gera os PNGs a partir de assets/banner.svg. Requer Playwright e Chrome instalados.
const fs=require('fs'),path=require('path'),{chromium}=require('playwright')
const pasta=path.join(__dirname,'..','assets')
const svg=fs.readFileSync(path.join(pasta,'banner.svg'),'utf8')
;(async()=>{
 const browser=await chromium.launch({channel:'chrome'})
 try{
  // Capa do README e imagem social do GitHub, que pede 1280x640.
  for(const [nome,height,escala] of [['banner.png',400,2],['social-preview.png',640,1]]){
   const page=await browser.newPage({viewport:{width:1280,height},deviceScaleFactor:escala,offline:true})
   await page.setContent('<style>body{margin:0;height:100vh;display:grid;align-content:center;background:linear-gradient(90deg,#123634 600px,#0E2B2A 600px)}svg{display:block;width:1280px;overflow:visible}</style>'+svg)
   await page.screenshot({path:path.join(pasta,nome)})
   await page.close()
  }
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exit(1)})

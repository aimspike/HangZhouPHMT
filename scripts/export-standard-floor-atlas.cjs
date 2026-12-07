const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const lib=path.resolve(__dirname,'../references/phmt/standard-floor-cad-20261207');
(async()=>{const b=await chromium.launch({headless:true,executablePath:process.env.CHROME_PATH||'C:/Program Files/Google/Chrome/Application/chrome.exe'});try{
 const p=await b.newPage({viewport:{width:1600,height:1100},deviceScaleFactor:1});
 for(const dir of ['drawings','sources'])for(const f of fs.readdirSync(path.join(lib,dir)).filter(x=>x.endsWith('.svg'))){
  await p.goto(pathToFileURL(path.join(lib,dir,f)).href);await p.evaluate(()=>document.fonts.ready);
  await p.locator('svg').first().screenshot({path:path.join(lib,dir,f.replace('.svg','.png'))});
 }
 await p.goto(pathToFileURL(path.join(lib,'print.html')).href);
 await p.evaluate(()=>document.fonts.ready);await p.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth));
 await p.pdf({path:path.join(lib,'review.pdf'),preferCSSPageSize:true,printBackground:true,displayHeaderFooter:false});
 console.log('Exported 10 review plates, 4 source previews, and vector PDF');
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});

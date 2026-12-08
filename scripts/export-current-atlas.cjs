const path=require('path'),fs=require('fs'),{pathToFileURL}=require('url');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE);
const lib=path.resolve(__dirname,'../references/phmt/current-atlas-20261202');
(async()=>{const browser=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});try{
 const p=await browser.newPage({viewport:{width:1122,height:793}});await p.goto(pathToFileURL(path.join(lib,'index.html')).href);await p.evaluate(()=>{document.querySelectorAll('img').forEach(i=>i.loading='eager');return document.fonts.ready});await p.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth));
 await p.locator('a[href]').evaluateAll(xs=>xs.forEach(a=>{const v=a.getAttribute('href');if(!/^https?:/.test(v))a.href=new URL(v,'https://aimspike.github.io/HangZhouPHMT/preview/main/library/current-atlas-20261202/').href}));
 await p.pdf({path:path.join(lib,'current-atlas.pdf'),preferCSSPageSize:true,printBackground:true,displayHeaderFooter:false});
 await p.setViewportSize({width:1600,height:1100});for(const f of fs.readdirSync(path.join(lib,'drawings')).filter(x=>x.endsWith('.svg'))){await p.goto(pathToFileURL(path.join(lib,'drawings',f)).href);await p.evaluate(()=>document.fonts.ready);await p.locator('svg').first().screenshot({path:path.join(lib,'drawings',f.replace('.svg','.png'))})}
 console.log('Exported current atlas PDF and PNGs');
}finally{await browser.close()}})().catch(e=>{console.error(e);process.exitCode=1});

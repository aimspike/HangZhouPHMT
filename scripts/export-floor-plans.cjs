/* Print the authored atlas and render each vector plan through Chromium. */
const path=require('path'),fs=require('fs');
const {pathToFileURL}=require('url');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE);
const lib=path.resolve(__dirname,'../references/phmt/floor-plans');
(async()=>{
 const browser=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
 try{
  const page=await browser.newPage({viewport:{width:1122,height:793},deviceScaleFactor:1});
  await page.goto(pathToFileURL(path.join(lib,'booklet.html')).href);
  await page.evaluate(()=>document.fonts.ready);
  await page.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth));
  await page.pdf({path:path.join(lib,'floor-plans.pdf'),preferCSSPageSize:true,printBackground:true,displayHeaderFooter:false});
  await page.setViewportSize({width:720,height:850});
  for(const name of fs.readdirSync(path.join(lib,'assets')).filter(n=>n.endsWith('.svg'))){
   await page.goto(pathToFileURL(path.join(lib,'assets',name)).href);
   await page.evaluate(()=>document.fonts.ready);
   await page.locator('svg').screenshot({path:path.join(lib,'assets',name.replace('.svg','.png'))});
  }
  console.log(JSON.stringify({pdf:'floor-plans.pdf',png:18}));
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});

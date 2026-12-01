/* Render the authored vector drawings and print the complete room atlas. */
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE);
const lib=path.resolve(__dirname,'../references/phmt/room-plans-2025');
(async()=>{const browser=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
try{const page=await browser.newPage({viewport:{width:1122,height:793}});
 await page.goto(pathToFileURL(path.join(lib,'booklet.html')).href);await page.evaluate(()=>document.fonts.ready);await page.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth));
 await page.pdf({path:path.join(lib,'room-plans.pdf'),preferCSSPageSize:true,printBackground:true,displayHeaderFooter:false});
 await page.setViewportSize({width:1120,height:840});
 const files=fs.readdirSync(path.join(lib,'assets')).filter(n=>n.endsWith('.svg'));
 for(const name of files){await page.goto(pathToFileURL(path.join(lib,'assets',name)).href);await page.evaluate(()=>document.fonts.ready);await page.locator('svg').screenshot({path:path.join(lib,'assets',name.replace('.svg','.png'))})}
 console.log(JSON.stringify({pdf:'room-plans.pdf',png:files.length}));
}finally{await browser.close()}})().catch(e=>{console.error(e);process.exitCode=1});

/* Source archive validation: served bytes, links, and readable responsive pages. */
const fs=require('fs'),path=require('path'),assert=require('assert/strict'),crypto=require('crypto');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE);
const root=path.resolve(__dirname,'..'),name='89a-source-review-20261207',lib=path.join(root,'docs/library',name);
const base=process.env.SOURCE_89A_URL||'http://127.0.0.1:8893/docs/library/'+name+'/';
const output=process.env.SOURCE_89A_EVIDENCE||'validation/89a-source-local.json';
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const report={date:'2026-12-07',url:base,result:'running',resources:[],viewports:[],errors:[]};
(async()=>{try{
 const hashes=JSON.parse(fs.readFileSync(path.join(lib,'assets.sha256.json'))),data=JSON.parse(fs.readFileSync(path.join(lib,'manifest.json')));
 const files=[...Object.keys(hashes),'assets.sha256.json','sources.zip'];
 for(const n of files){const r=await fetch(new URL(n,base),{signal:AbortSignal.timeout(45000)});assert.equal(r.status,200,n);const b=Buffer.from(await r.arrayBuffer());assert.equal(hash(b),hash(fs.readFileSync(path.join(lib,n))),n);report.resources.push({file:n,sha256:hash(b),bytes:b.length})}
 const browser=await chromium.launch({headless:true,executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe'});
 try{
  for(const viewport of [{width:1280,height:900},{width:390,height:844},{width:320,height:740},{width:740,height:360}]){
   const page=await browser.newPage({viewport});page.on('pageerror',e=>report.errors.push(e.message));let external=[];page.on('request',r=>{if(new URL(r.url()).origin!==new URL(base).origin)external.push(r.url())});
   for(const relative of ['','s/A89-HQ.html','s/A89-DIM.html']){
    await page.goto(new URL(relative,base).href);await page.evaluate(()=>document.fonts.ready);await page.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth));
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false,relative+' overflow');
    const links=await page.locator('a[href]').evaluateAll(xs=>xs.map(a=>a.href).filter(h=>new URL(h).origin===location.origin));
    for(const href of new Set(links))assert.equal((await page.request.head(href.split('#')[0])).status(),200,href);
    if(relative){const a=data.assets.find(a=>relative.includes(a.id));assert.deepEqual(await page.locator('img').evaluateAll(xs=>xs.map(i=>[i.naturalWidth,i.naturalHeight])),[[a.width,a.height]]);}
    const folder=path.join(root,'work/89a-search-20261207',output.includes('public')?'public':'local');fs.mkdirSync(folder,{recursive:true});await page.screenshot({path:path.join(folder,`${viewport.width}-${relative.replaceAll('/','-')||'index'}.png`),fullPage:viewport.width===1280});
   }
   assert.deepEqual(external,[]);report.viewports.push({...viewport,pages:3,overflow:false,imagesDecoded:true,localLinksResolved:true,externalDependencies:0});await page.close();
  }
 }finally{await browser.close()}
 assert.deepEqual(report.errors,[]);report.result='passed';console.log('9 archive resources, two source images and 12 responsive pages passed');
 }finally{fs.writeFileSync(path.join(root,output),JSON.stringify(report,null,2)+'\n')}})().catch(e=>{console.error(e);process.exitCode=1});

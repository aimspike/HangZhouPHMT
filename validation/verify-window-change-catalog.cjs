/* Verify the actual catalog, downloadable bytes, all page previews and navigation. */
const fs=require('fs'),path=require('path'),crypto=require('crypto'),assert=require('assert/strict');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE);
const root=path.resolve(__dirname,'..'),local=path.join(root,'docs/library/window-change-2025');
const base=new URL(process.env.WINDOW_CATALOG_URL||'http://127.0.0.1:8879/docs/library/window-change-2025/');
const report={date:'2026-11-30',url:base.href,resources:[],cases:[],errors:[],result:'running'};
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
async function resource(name,expected){
  for(let attempt=0;attempt<2;attempt++){
    try{const r=await fetch(new URL(name,base),{signal:AbortSignal.timeout(180000)});assert.equal(r.status,200,name);assert.equal(hash(Buffer.from(await r.arrayBuffer())),expected,name);return name}
    catch(e){if(attempt===1)throw e}
  }
}
(async()=>{try{
  const files=Object.entries(JSON.parse(fs.readFileSync(path.join(local,'assets.sha256.json'))));
  assert.equal(files.length,57);
  for(let i=0;i<files.length;i+=3){
    const results=await Promise.allSettled(files.slice(i,i+3).map(([n,h])=>resource(n,h)));
    for(const r of results){if(r.status==='rejected')throw r.reason;report.resources.push(r.value)}
  }
  const browser=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
  try{for(const viewport of [{width:1280,height:900},{width:390,height:844},{width:320,height:740},{width:740,height:360}]){
    const context=await browser.newContext({viewport}),page=await context.newPage(),external=[];
    page.setDefaultTimeout(60000);page.on('pageerror',e=>report.errors.push(e.message));
    page.on('request',r=>{if(new URL(r.url()).origin!==base.origin)external.push(r.url())});
    await page.goto(base.href);await page.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth>0));
    assert.equal(await page.locator('.card').count(),6);
    assert.equal(await page.locator('.pages figure').count(),41);
    assert.equal(await page.locator('.core-image a').getAttribute('href'),'files/W01-facade-window-optimization-20250825.pdf#page=8');
    assert.equal(await page.locator('#W01 a[href^="window-change-dossier.pdf"]').getAttribute('href'),'window-change-dossier.pdf#page=5');
    for(const [kind,n]of Object.entries({core:3,process:2,related:1,all:6})){
      await page.locator(`[data-filter="${kind}"]`).click();assert.equal(await page.locator('.card:visible').count(),n);
      assert.equal(await page.locator(`[data-filter="${kind}"]`).getAttribute('aria-pressed'),'true');
    }
    await page.locator('[data-filter="core"]').click();await page.locator('a[data-jump][href="#W06"]').click();
    assert.equal(await page.locator('.card:visible').count(),6);assert(await page.locator('#W06').isVisible());
    for(const id of ['W01','W02','W03','W04','W05','W06']){
      await page.locator(`#pages-${id} summary`).click();assert(await page.locator(`#pages-${id}`).evaluate(d=>d.open));
    }
    assert.equal(await page.locator('.pages figure:visible').count(),41);
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);
    const links=await page.locator('a[href]').evaluateAll(xs=>xs.map(a=>a.getAttribute('href'))),seen=new Set();
    for(const link of links){
      if(link.startsWith('#'))assert(await page.locator(link).count(),link);
      else if(!/^https?:/.test(link)){
        const url=new URL(link,base),target=url.href.split('#')[0];
        if(!seen.has(target)){seen.add(target);const result=await page.request.head(target);assert.equal(result.status(),200,link)}
      }
    }
    assert.deepEqual(external,[]);
    await page.locator('details').evaluateAll(ds=>ds.forEach(d=>d.open=false));
    await page.evaluate(()=>scrollTo(0,0));
    const shots=path.join(root,'work/window-change-20261130');fs.mkdirSync(shots,{recursive:true});
    await page.screenshot({path:path.join(shots,`catalog-${viewport.width}.png`),fullPage:true});
    report.cases.push({viewport,cards:6,previewPages:41,filters:'passed',directoryJump:'passed',allLinks:'passed',overflow:false,externalRequests:0});
    await context.close();
  }}finally{await browser.close()}
  assert.deepEqual(report.errors,[]);report.result='passed';
}finally{fs.writeFileSync(path.join(root,process.env.WINDOW_CATALOG_EVIDENCE||'validation/window-change-catalog-local.json'),JSON.stringify(report,null,2)+'\n')}})().catch(e=>{console.error(e.message);process.exitCode=1});

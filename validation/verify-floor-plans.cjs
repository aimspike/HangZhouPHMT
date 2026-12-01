/* Exercise the real library and every exported state, rather than a copy of its JS. */
const fs=require('fs'),path=require('path'),assert=require('assert/strict'),crypto=require('crypto');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE);
const root=path.resolve(__dirname,'..'),lib=path.join(root,'docs/library/floor-plans');
const base=new URL(process.env.FLOOR_PLANS_URL||'http://127.0.0.1:8882/docs/library/floor-plans/');
const report={date:'2026-12-01',url:base.href,resources:[],cases:[],errors:[],result:'running'};
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
(async()=>{try{
 const files=JSON.parse(fs.readFileSync(path.join(lib,'assets.sha256.json')));
 for(const [n,h]of Object.entries(files)){
  assert.equal(hash(fs.readFileSync(path.join(lib,n))),h,n);
  assert.equal(hash(fs.readFileSync(path.join(root,'references/phmt/floor-plans',n))),h,n);
 }
 const entries=[...Object.entries(files),['floor-plans-reviewed.zip',hash(fs.readFileSync(path.join(lib,'floor-plans-reviewed.zip')))]];
 for(let i=0;i<entries.length;i+=4){
  const rr=await Promise.allSettled(entries.slice(i,i+4).map(async([n,h])=>{
   const response=await fetch(new URL(n,base),{signal:AbortSignal.timeout(120000)});assert.equal(response.status,200,n);
   const b=Buffer.from(await response.arrayBuffer());
   // Git may check HTML/text out as CRLF in Pages; compare normalized text.
   const expected=fs.readFileSync(path.join(lib,n));
   if(/\.(html|md|json|svg)$/.test(n))assert.equal(b.toString().replace(/\r\n/g,'\n'),expected.toString().replace(/\r\n/g,'\n'),n);
   else assert.equal(hash(b),h,n);
   return n;
  }));
  for(const r of rr){if(r.status==='rejected')throw r.reason;report.resources.push(r.value)}
 }
 const browser=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
 try{for(const viewport of [{width:1280,height:900},{width:390,height:844},{width:320,height:740},{width:740,height:360}]){
  const context=await browser.newContext({viewport}),page=await context.newPage(),external=[];
  page.on('pageerror',e=>report.errors.push(e.message));
  page.on('request',r=>{if(new URL(r.url()).origin!==base.origin)external.push(r.url())});
  await page.goto(base.href);await page.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth));
  assert.equal(await page.locator('.plan-card').count(),3);
  assert.equal(await page.locator('#A [data-stage=notice]').getAttribute('aria-pressed'),'true');
  assert((await page.locator('#A .stage-caption').textContent()).includes('拆除900mm窗下墙'));
  for(const id of ['A','B','C']){
   const card=page.locator('#'+id);
   for(const stage of ['original','notice','combined']){
    await card.locator(`[data-stage=${stage}]`).click();
    await page.waitForFunction(()=>[...document.querySelectorAll('.diagram')].every(i=>i.complete&&i.naturalWidth));
    assert.equal(await card.locator(`[data-stage=${stage}]`).getAttribute('aria-pressed'),'true');
    for(const [selector,suffix]of [['svg-download','source.svg'],['png-download','source.png'],['mirror-svg-download','mirror.svg'],['mirror-png-download','mirror.png']])assert.equal(await card.locator('.'+selector).getAttribute('href'),`assets/${id}-${stage}-${suffix}`);
    assert.equal(await card.locator('.diagram').nth(1).getAttribute('src'),`assets/${id}-${stage}-mirror.svg`);
    assert((await card.locator('.stage-caption').textContent()).length>15);
   }
   await card.locator('summary').click();assert(await card.locator('details').evaluate(d=>d.open));
   assert.equal(await card.locator('.evidence img').count(),4);
  }
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);
  assert.deepEqual(external,[]);
  const links=await page.locator('a[href]').evaluateAll(xs=>xs.map(a=>a.getAttribute('href'))),seen=new Set();
  for(const href of links){
   if(href.startsWith('#'))assert.equal(await page.locator(href).count(),1);
   else if(!/^https?:/.test(href)){
    const target=new URL(href,base).href.split('#')[0];if(seen.has(target))continue;seen.add(target);
    assert.equal((await page.request.head(target)).status(),200,href);
   }
  }
  const dir=path.join(root,'work/floor-plans',process.env.FLOOR_PLANS_EVIDENCE?'public':'local');fs.mkdirSync(dir,{recursive:true});
  await page.locator('details').evaluateAll(ds=>ds.forEach(d=>d.open=false));await page.evaluate(()=>scrollTo(0,0));
  await page.screenshot({path:path.join(dir,`catalog-${viewport.width}.png`),fullPage:true});
  await page.locator('#C').screenshot({path:path.join(dir,`C-${viewport.width}.png`)});
  report.cases.push({viewport,plans:3,stateSelections:9,mirrorDownloads:18,details:3,links:'passed',overflow:false,externalRequests:0});
  await context.close();
 }
 const p=await browser.newPage({viewport:{width:1122,height:793}});
 await p.goto(new URL('booklet.html',base).href);await p.evaluate(()=>document.fonts.ready);
 await p.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth));
 assert.equal(await p.locator('.sheet').count(),8);
 assert.deepEqual(await p.locator('.sheet').evaluateAll(ss=>ss.map(s=>({page:s.scrollHeight>s.clientHeight,horizontal:s.scrollWidth>s.clientWidth}))),Array(8).fill({page:false,horizontal:false}));
 for(const s of await p.locator('.print-notes,.print-bottom,.intro-cols').all()){
  assert(await s.evaluate(e=>e.getBoundingClientRect().bottom<e.closest('.sheet').querySelector('footer').getBoundingClientRect().top),'print content above footer');
 }
 }finally{await browser.close()}
 assert.deepEqual(report.errors,[]);report.result='passed';
 }finally{fs.writeFileSync(path.join(root,process.env.FLOOR_PLANS_EVIDENCE||'validation/floor-plans-local.json'),JSON.stringify(report,null,2)+'\n')}})().catch(e=>{console.error(e);process.exitCode=1});

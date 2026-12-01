const fs=require('fs'),path=require('path'),assert=require('assert/strict'),crypto=require('crypto');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE);
const root=path.resolve(__dirname,'..'),lib=path.join(root,'docs/library/plan-review-20261201');
const base=new URL(process.env.PLAN_REVIEW_URL||'http://127.0.0.1:8879/docs/library/plan-review-20261201/');
const output=process.env.PLAN_REVIEW_EVIDENCE||'validation/plan-review-local.json';
const report={date:'2026-12-01',url:base.href,resources:[],cases:[],errors:[],result:'running'};
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
async function resource(n,digest){
 for(let i=0;i<3;i++)try{
  const response=await fetch(new URL(n,base),{signal:AbortSignal.timeout(60000)});assert.equal(response.status,200,n);
  const b=Buffer.from(await response.arrayBuffer()),local=fs.readFileSync(path.join(lib,n));
  if(/\.(html|md|json|svg)$/.test(n))assert.equal(b.toString().replace(/\r\n/g,'\n'),local.toString().replace(/\r\n/g,'\n'),n);
  else assert.equal(hash(b),digest,n);
  return {name:n,bytes:b.length,match:true};
 }catch(e){if(i===2)throw e}
}
(async()=>{try{
 const manifest=JSON.parse(fs.readFileSync(path.join(lib,'manifest.json'))),files=JSON.parse(fs.readFileSync(path.join(lib,'assets.sha256.json')));
 const entries=[...Object.entries(files),...['assets.sha256.json','plan-review-reviewed.zip'].map(n=>[n,hash(fs.readFileSync(path.join(lib,n)))])];
 for(let i=0;i<entries.length;i+=4){const rr=await Promise.allSettled(entries.slice(i,i+4).map(([n,h])=>resource(n,h)));for(const r of rr){if(r.status==='rejected')throw r.reason;report.resources.push(r.value)}}
 const browser=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
 try{
  for(const viewport of [{width:1280,height:900},{width:390,height:844},{width:320,height:740},{width:740,height:360}]){
   const page=await browser.newPage({viewport}),external=[];
   page.on('pageerror',e=>report.errors.push(e.message));page.on('request',r=>{const u=new URL(r.url());if(u.protocol!=='data:'&&u.origin!==base.origin)external.push(r.url())});
   await page.goto(base.href);await page.evaluate(()=>document.fonts.ready);
   await page.locator('details').evaluateAll(xs=>xs.forEach(x=>x.open=true));
   await page.locator('img').evaluateAll(xs=>xs.forEach(x=>x.loading='eager'));
   await page.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth));
   assert.equal(await page.locator('.sheet').count(),27);assert.equal(await page.locator('#drawing-gallery figure').count(),18);assert.equal(await page.locator('#source-pages figure').count(),15);
   assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false,'page overflow '+viewport.width);
   const links=await page.locator('a[href]').evaluateAll(xs=>xs.map(x=>x.getAttribute('href'))),seen=new Set();
   for(const href of links){if(/^https?:/.test(href))continue;const u=new URL(href,base);u.hash='';if(seen.has(u.href))continue;seen.add(u.href);assert.equal((await page.request.head(u.href)).status(),200,href)}
   assert.deepEqual(external,[]);
   const dir=path.join(root,'work/plan-audit-20261201',output.includes('public')?'public':'local');fs.mkdirSync(dir,{recursive:true});
   await page.evaluate(()=>scrollTo(0,0));await page.screenshot({path:path.join(dir,`report-${viewport.width}.png`)});
   report.cases.push({viewport,corePages:27,galleryDrawings:18,originalPagePreviews:15,images:'loaded',links:seen.size,overflow:false,externalRequests:0});await page.close();
  }
  const print=await browser.newPage({viewport:{width:1122,height:793}});await print.goto(base.href);await print.emulateMedia({media:'print'});await print.evaluate(()=>document.fonts.ready);
  const overflow=await print.locator('.sheet').evaluateAll(xs=>xs.map((e,i)=>{const footer=e.querySelector('footer').getBoundingClientRect();const bad=[...e.children].filter(x=>x.tagName!=='FOOTER').some(x=>x.getBoundingClientRect().bottom>footer.top-2);return {page:i+1,bad,h:e.scrollHeight>e.clientHeight,w:e.scrollWidth>e.clientWidth}}).filter(x=>x.bad||x.h||x.w));
  assert.deepEqual(overflow,[]);report.printPagesWithoutOverflow=27;await print.close();
  const svg=await browser.newPage();let count=0;
  for(const name of manifest.drawings){
   await svg.goto(new URL(name,base).href);await svg.evaluate(()=>document.fonts.ready);
   const outside=await svg.locator('text').evaluateAll(xs=>xs.filter(x=>{const b=x.getBBox();return b.x<0||b.y<0||b.x+b.width>1600.5||b.y+b.height>1100.5}).map(x=>x.textContent));assert.deepEqual(outside,[],name);
   // Source overlays and before/after diagrams have embedded, loadable originals.
   const imageCount=await svg.locator('image').count();if(/structure/.test(name))assert.equal(imageCount,1);if(/window-detail/.test(name))assert.equal(imageCount,2);
   count++;
  }
  report.svgTextBoundsChecked=count;await svg.close();
  // Confirm current audit is discoverable from each existing public catalog.
  report.catalogs=[];
  for(const name of ['phmt-drawings','window-change-2025','floor-plans','room-plans-2025']){
   const p=await browser.newPage({viewport:{width:390,height:844}});await p.goto(new URL('../'+name+'/',base).href);
   assert.equal(await p.locator('[data-current-review] a').getAttribute('href'),'../plan-review-20261201/');
   assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false,name);
   for(const f of ['index.html','README.md','assets.sha256.json']){
    const r=await fetch(new URL('../'+name+'/'+f,base));assert.equal(r.status,200);
    assert.equal((await r.text()).replace(/\r\n/g,'\n'),fs.readFileSync(path.join(root,'docs/library',name,f),'utf8').replace(/\r\n/g,'\n'),name+'/'+f);
   }
   report.catalogs.push({name,currentAuditLink:true,modifiedTextMatches:true});await p.close();
  }
 }finally{await browser.close()}
 assert.deepEqual(report.errors,[]);report.result='passed';
 }finally{fs.writeFileSync(path.join(root,output),JSON.stringify(report,null,2)+'\n')}})().catch(e=>{console.error(e);process.exitCode=1});

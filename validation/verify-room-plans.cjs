const fs=require('fs'),path=require('path'),assert=require('assert/strict'),crypto=require('crypto');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE);
const root=path.resolve(__dirname,'..'),lib=path.join(root,'docs/library/room-plans-2025');
const base=new URL(process.env.ROOM_PLANS_URL||'http://127.0.0.1:8879/docs/library/room-plans-2025/');
const report={date:'2026-12-01',url:base.href,resources:[],cases:[],errors:[],result:'running'};
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
async function resource(n,h){for(let i=0;i<3;i++){try{const r=await fetch(new URL(n,base),{signal:AbortSignal.timeout(150000)});assert.equal(r.status,200,n);const b=Buffer.from(await r.arrayBuffer());if(/\.(html|md|json|svg)$/.test(n))assert.equal(b.toString().replace(/\r\n/g,'\n'),fs.readFileSync(path.join(lib,n),'utf8').replace(/\r\n/g,'\n'),n);else assert.equal(hash(b),h,n);return n}catch(e){if(i===2)throw e}}}
(async()=>{try{
 const data=JSON.parse(fs.readFileSync(path.join(lib,'manifest.json'))),files=JSON.parse(fs.readFileSync(path.join(lib,'assets.sha256.json')));
 const entries=[...Object.entries(files),['room-plans-reviewed.zip',hash(fs.readFileSync(path.join(lib,'room-plans-reviewed.zip')))]];
 for(let i=0;i<entries.length;i+=4){const rr=await Promise.allSettled(entries.slice(i,i+4).map(([n,h])=>resource(n,h)));for(const r of rr){if(r.status==='rejected')throw r.reason;report.resources.push(r.value)}}
 const browser=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
 try{for(const viewport of [{width:1280,height:900},{width:390,height:844},{width:320,height:740},{width:740,height:360}]){
  const page=await browser.newPage({viewport}),external=[];page.setDefaultTimeout(90000);
  page.on('pageerror',e=>report.errors.push(e.message));page.on('request',r=>{if(new URL(r.url()).origin!==base.origin)external.push(r.url())});
  await page.goto(base.href);await page.locator('img').evaluateAll(xs=>xs.forEach(i=>i.loading='eager'));
  await page.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth));
  assert.equal(await page.locator('.room-card').count(),31);
  for(const [family,count]of [['A',11],['B',11],['C',9],['all',31]]){
   await page.locator(`button[data-family=${family}]`).click();assert.equal(await page.locator('.room-card:visible').count(),count);
   for(const orientation of ['mirror','source']){
    await page.locator(`[data-orientation=${orientation}]`).click();await page.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth));
    assert.equal(await page.locator(`[data-orientation=${orientation}]`).getAttribute('aria-pressed'),'true');
    for(const link of await page.locator('.downloads a[data-download]').all()){
     const type=await link.getAttribute('data-download'),name=await link.getAttribute('data-name');assert.equal(await link.getAttribute('href'),`assets/${name}-${orientation}.${type}`);
    }
    for(const image of await page.locator('img[data-source]').all()){
     assert.equal(await image.getAttribute('src'),`assets/${await image.getAttribute('data-source')}-${orientation}.svg`);
    }
   }
  }
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);
  const links=await page.locator('a[href]').evaluateAll(xs=>xs.map(a=>a.getAttribute('href'))),seen=new Set();
  for(const href of links){if(href.startsWith('#'))assert.equal(await page.locator(href).count(),1);else if(!/^https?:/.test(href)){const url=new URL(href,base).href.split('#')[0];if(seen.has(url))continue;seen.add(url);assert.equal((await page.request.head(url)).status(),200,href)}}
  assert.deepEqual(external,[]);
  const dir=path.join(root,'work/room-plans-20261201',process.env.ROOM_PLANS_EVIDENCE?'public':'local');fs.mkdirSync(dir,{recursive:true});
  await page.evaluate(()=>scrollTo(0,0));await page.screenshot({path:path.join(dir,`top-${viewport.width}.png`)});
  await page.locator('#A .whole').screenshot({path:path.join(dir,`A-${viewport.width}.png`)});
  report.cases.push({viewport,families:3,spaces:31,selectionStates:8,downloads:'passed',links:'passed',overflow:false,externalRequests:0});await page.close();
 }
 const p=await browser.newPage({viewport:{width:1122,height:793}});await p.goto(new URL('booklet.html',base).href);await p.evaluate(()=>document.fonts.ready);await p.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth));assert.equal(await p.locator('.sheet').count(),38);
 assert.deepEqual(await p.locator('.sheet').evaluateAll(xs=>xs.map(e=>({x:e.scrollWidth>e.clientWidth,y:e.scrollHeight>e.clientHeight}))),Array(38).fill({x:false,y:false}));
 await p.close();
 // Check every authored SVG, including room names and mirrored page labels.
 const svgPage=await browser.newPage();let svgChecks=0;
 for(const e of data.exports){await svgPage.goto(new URL(e.svg,base).href);await svgPage.evaluate(()=>document.fonts.ready);const outside=await svgPage.locator('text').evaluateAll(xs=>xs.filter(x=>{const b=x.getBBox();return b.x<0||b.y<0||b.x+b.width>1120.5||b.y+b.height>840.5}).map(x=>x.textContent));assert.deepEqual(outside,[],e.svg);svgChecks++}
 report.svgTextBoundsChecked=svgChecks;await svgPage.close();
 }finally{await browser.close()}
 assert.deepEqual(report.errors,[]);report.result='passed';
 }finally{fs.writeFileSync(path.join(root,process.env.ROOM_PLANS_EVIDENCE||'validation/room-plans-local.json'),JSON.stringify(report,null,2)+'\n')}})().catch(e=>{console.error(e);process.exitCode=1});

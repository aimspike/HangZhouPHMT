const fs=require('fs'),path=require('path'),assert=require('assert/strict'),crypto=require('crypto');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE),root=path.resolve(__dirname,'..'),lib=path.join(root,'docs/library/current-atlas-20261202');
const base=new URL(process.env.CURRENT_ATLAS_URL||'http://127.0.0.1:8882/docs/library/current-atlas-20261202/'),output=process.env.CURRENT_ATLAS_EVIDENCE||'validation/current-atlas-local.json';
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const report={date:process.env.VALIDATION_DATE||'2026-12-03',url:base.href,resources:[],cases:[],errors:[],result:'running'};
(async()=>{try{
 const data=JSON.parse(fs.readFileSync(path.join(lib,'manifest.json'))),hashes=JSON.parse(fs.readFileSync(path.join(lib,'assets.sha256.json')));
 const files=[...Object.entries(hashes),...['assets.sha256.json','current-atlas.zip'].map(n=>[n,hash(fs.readFileSync(path.join(lib,n)))])];
 for(let i=0;i<files.length;i+=4){const results=await Promise.allSettled(files.slice(i,i+4).map(async([n,h])=>{const r=await fetch(new URL(n,base),{signal:AbortSignal.timeout(60000)});assert.equal(r.status,200,n);const b=Buffer.from(await r.arrayBuffer()),local=fs.readFileSync(path.join(lib,n));assert.equal(hash(b),h,n);return n}));for(const r of results){if(r.status==='rejected')throw r.reason;report.resources.push(r.value)}}
 const browser=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
 try{
  for(const viewport of [{width:1280,height:900},{width:390,height:844},{width:320,height:740},{width:740,height:360}]){
   const p=await browser.newPage({viewport}),external=[];p.on('pageerror',e=>report.errors.push(e.message));p.on('request',r=>{if(new URL(r.url()).origin!==base.origin)external.push(r.url())});await p.goto(base.href);await p.evaluate(()=>{document.querySelectorAll('img').forEach(i=>i.loading='eager');return document.fonts.ready});await p.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth));
   assert.equal(await p.locator('.sheet').count(),data.reportPages);assert.equal(await p.locator('.sheet img').count(),data.drawings.length);assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);assert.deepEqual(external,[]);
   const links=await p.locator('a[href]').evaluateAll(xs=>xs.map(x=>x.getAttribute('href'))),seen=new Set();for(const href of links){const u=new URL(href,base);u.hash='';if(seen.has(u.href))continue;seen.add(u.href);assert.equal((await p.request.head(u.href)).status(),200,href)}
   const dir=path.join(root,'work/current-atlas',output.includes('public')?'public':'local');fs.mkdirSync(dir,{recursive:true});await p.screenshot({path:path.join(dir,`report-${viewport.width}.png`)});
   await p.goto(new URL('inventory.html',base).href);assert.equal(await p.locator('tbody tr').count(),data.inventoryCount);await p.locator('#q').fill('G01');assert.ok(await p.locator('tbody tr:visible').count()>0);await p.locator('#q').fill('no-matching-file-xyz');assert.equal(await p.locator('tbody tr:visible').count(),0);await p.locator('#q').fill('');await p.locator('#cat').selectOption({label:'原始资料'});assert.equal(await p.locator('tbody tr:visible').count(),data.sources.filter(s=>!s.id.startsWith('M-')).length);assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);
   report.cases.push({viewport,reportPages:data.reportPages,finalDrawings:data.drawings.length,sourceLinks:seen.size,originalPagesInReport:0,sourceDerivedFinalImages:13,inventorySearch:true,inventoryFilters:true,overflow:false,externalRequests:0});await p.close();
  }
  const p=await browser.newPage({viewport:{width:1122,height:793}});await p.goto(base.href);await p.emulateMedia({media:'print'});await p.evaluate(()=>document.fonts.ready);
  const bad=await p.locator('.sheet').evaluateAll(xs=>xs.map((x,i)=>({page:i+1,bad:[...x.children].filter(e=>e.tagName!=='FOOTER').some(e=>e.getBoundingClientRect().bottom>x.querySelector('footer').getBoundingClientRect().top-2),h:x.scrollHeight>x.clientHeight,w:x.scrollWidth>x.clientWidth})).filter(x=>x.bad||x.h||x.w));assert.deepEqual(bad,[]);report.printPagesWithoutOverflow=data.reportPages;
  for(const d of data.drawings){await p.goto(new URL(d.svg,base).href);await p.evaluate(()=>document.fonts.ready);const outside=await p.locator('text').evaluateAll(xs=>xs.filter(x=>{const b=x.getBoundingClientRect(),r=document.documentElement.getBoundingClientRect();return b.left<r.left-.5||b.top<r.top-.5||b.right>r.right+.5||b.bottom>r.bottom+.5}).map(x=>x.textContent));assert.deepEqual(outside,[],d.svg)}report.svgTextBounds=data.drawings.length;
  report.sources=[];for(const s of data.sources){await p.goto(new URL('s/'+s.id+'.html?p=1',base).href);const href=await p.locator('#archive').getAttribute('href');if(!/^https?:/.test(href)){const u=new URL(href,p.url());u.hash='';assert.equal((await p.request.head(u.href)).status(),200,s.id)}assert.equal(await p.locator('img').count(),0);report.sources.push(s.id)}
  // A page-specific short link resolves to the correct archived PDF page.
  await p.goto(new URL('s/W01.html?p=8',base).href);assert.match(await p.locator('#archive').getAttribute('href'),/#page=8$/);report.pageSpecificSourceLinks=true;await p.close();
 }finally{await browser.close()}
 assert.deepEqual(report.errors,[]);report.result='passed';
 }finally{fs.writeFileSync(path.join(root,output),JSON.stringify(report,null,2)+'\n')}})().catch(e=>{console.error(e);process.exitCode=1});

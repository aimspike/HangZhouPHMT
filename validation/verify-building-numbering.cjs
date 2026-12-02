/* Verify source correspondence and actual runtime placement across families. */
const fs=require('fs'),path=require('path'),assert=require('assert/strict'),crypto=require('crypto'),cp=require('child_process');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE);
const base=process.env.HOUSE_URL||'http://127.0.0.1:8882/docs/',output=process.env.NUMBER_REPORT||'validation/building-numbering-local.json';
const review=JSON.parse(fs.readFileSync('references/phmt/building-number-20261202/review.json'));
const source=JSON.parse(fs.readFileSync('src/site-environment.json'));
const report={date:'2026-12-02',url:base,cases:[],errors:[],officialDoorplateMappingConfirmed:false,scope:'1 northeast is user-confirmed; other three are provisional image registration. Phone viewport is simulated.'};
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
(async()=>{try{
 assert.equal(review.officialDoorplateMappingConfirmed,false);
 assert.deepEqual(review.adoptedNorthRowWestToEast,['2','1']);assert.deepEqual(review.adoptedSouthRowWestToEast,['3','4']);
 assert.equal(review.mapping.filter(r=>r.confidence==='user-confirmed').length,1);
 assert.equal(review.mapping.find(r=>r.finalId==='1').confidence,'user-confirmed');
 const expected={'1':[28,-34,'4'],'2':[-28,-34,'3'],'3':[-28,34,'2'],'4':[28,34,'1']};
 for(const b of source.buildings){assert.deepEqual([...b.position,b.engineeringId],expected[b.id]);assert.deepEqual(review.mapping.find(r=>r.finalId===b.id).position,b.position)}
 assert.equal(JSON.parse(fs.readFileSync('validation/building-number-review.json')).result,'superseded-for-final-numbering');
 for(const s of review.sources)assert.equal(hash(fs.readFileSync('references/phmt/building-number-20261202/'+s.file)),s.sha256);
 const protectedPaths=['assets','plans','src/plan-layout.json','src/bake-source.json','src/baked-lighting.json','src/baked-lighting-east-solar.json','src/apartments','src/interior.js','src/apartment-decor.js','src/decor-preset-a.js','references/phmt/drawings/files','references/phmt/window-change-2025/files'];
 assert.equal(cp.execFileSync('git',['diff','9030436','--name-only','--',...protectedPaths],{encoding:'utf8'}).trim(),'');report.protectedOriginalsArchitectureBakesUnchanged=true;
 const browser=await chromium.launch({headless:true,executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',args:['--enable-unsafe-swiftshader']});
 try{for(const width of [1280,390]){
  const context=await browser.newContext({viewport:{width,height:width===1280?900:844},serviceWorkers:'block',...(width===390?{isMobile:true,hasTouch:true}:{})});
  await context.addInitScript(()=>{window.__numberWrites=0;const set=Storage.prototype.setItem;Storage.prototype.setItem=function(...args){__numberWrites++;return set.apply(this,args)}});
  const p=await context.newPage();p.setDefaultTimeout(180000);p.on('pageerror',e=>report.errors.push(e.message));
  await p.addLocatorHandler(p.locator('#appreciationDialog:not([hidden])'),()=>p.locator('#closeAppreciation').click());
  for(const id of ['1','2','3','4']){
   const unit=id==='1'?'01':'02';await p.goto(base+`?building=${id}&floor=18&unit=${unit}&decor=a`);
   await p.waitForFunction(id=>window.houseBoot?.ready&&window.houseViewer?.environment.selectedBuilding===id&&houseViewer.staticLighting.enabled&&houseViewer.staticLighting.reason==='matched fixed state',id);
   const state=await p.evaluate(()=>({environment:houseViewer.environment,residence:houseViewer.residence,side:houseViewer.apartmentSide,roof:houseViewer.roofCoverage().gaps,baked:houseViewer.bakedMaps,lights:document.querySelector('#showLights').checked,locked:document.querySelector('#showLights').disabled,writes:__numberWrites,overflow:document.documentElement.scrollWidth>innerWidth}));
   const b=source.buildings.find(b=>b.id===id),e=state.environment,profile=e.hostEnvelope;
   assert.equal(state.residence.address,id+'-18'+unit);assert.equal(e.sourceRevision,source.revision);assert.deepEqual(e.mainBuildings.map(b=>[b.id,b.position]),source.buildings.map(b=>[b.id,b.position]));
   assert.equal(state.side.family,id==='1'?'a':id==='4'?'c':'b');assert.equal(e.elevation,51);assert.equal(e.locationConfirmed,false);assert.equal(state.roof,0);assert(state.lights&&state.locked);assert.equal(state.writes,0);assert(!state.overflow);assert(profile);
   await p.locator('#communityOverview').click();assert.equal(await p.evaluate(()=>houseViewer.environment.overview),'community');
   const capture=path.resolve('work/building-number-20261202',`${width}-building-${id}.png`);await p.locator('canvas').first().screenshot({path:capture});
   report.cases.push({width,building:id,state,capture:path.relative(process.cwd(),capture)});
  }
  await p.goto(new URL('library/building-number-20261202/',base).href);assert(await p.locator('h1').innerText());assert.equal(await p.locator('table tr').count(),5);assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);
  for(const link of await p.locator('a[href]').evaluateAll(xs=>xs.map(a=>a.href))){if(new URL(link).origin===new URL(base).origin)assert.equal((await p.request.head(link)).status(),200,link)}
  await p.screenshot({path:path.resolve('work/building-number-20261202',`${width}-record.png`)});await context.close();
 }}finally{await browser.close()}
 assert.deepEqual(report.errors,[]);report.result='passed';console.log('8 actual WebGL placements, three families, source scope and numbering record passed');
 }finally{fs.writeFileSync(output,JSON.stringify(report,null,2)+'\n')}})().catch(e=>{console.error(e);process.exitCode=1});

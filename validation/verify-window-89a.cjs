/* Verify 2025 facade glazing + retained lining, all current modes and open platforms. */
const fs=require('fs'),path=require('path'),assert=require('assert/strict'),crypto=require('crypto');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE),root=path.resolve(__dirname,'..');
const url=process.env.HOUSE_URL||'http://127.0.0.1:8883/docs/';
const output=process.env.WINDOW_89A_EVIDENCE||'validation/window-89a-local.json';
const report={date:'2026-12-01',url,scope:'Chrome WebGL1; desktop and mobile/WeChat UA simulation, not physical devices',cases:[],errors:[],external:[],result:'pending'};
const layout=JSON.parse(fs.readFileSync(path.join(root,'src/plan-layout.json'))),source=JSON.parse(fs.readFileSync(path.join(root,'src/bake-source.json')));
const close=(a,b)=>assert(Math.abs(a-b)<1e-6,`${a} != ${b}`);
const settle=async p=>{await p.waitForFunction(()=>houseViewer.staticLighting.enabled&&houseViewer.renderQuality.probeReady);const n=await p.evaluate(()=>houseViewer.frames);await p.waitForFunction(n=>houseViewer.frames>n+2,n);};
const set=(p,id,value)=>p.locator('#'+id).evaluate((e,v)=>{if(e.type==='checkbox')e.checked=v;else e.value=v;e.dispatchEvent(new Event(e.type==='checkbox'||e.tagName==='SELECT'?'change':'input',{bubbles:true}));},value);
(async()=>{try{
 const browser=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true,args:['--enable-unsafe-swiftshader']});
 try{for(const spec of [{id:'pc',width:1280,height:900},{id:'wechat',width:390,height:844,mobile:true},{id:'small',width:320,height:740,mobile:true},{id:'landscape',width:740,height:360,mobile:true}]){
  const context=await browser.newContext({viewport:{width:spec.width,height:spec.height},...(spec.mobile?{isMobile:true,hasTouch:true,userAgent:'Mozilla/5.0 Mobile Chrome/120 MicroMessenger/8.0.50'}:{})});
  const page=await context.newPage();page.setDefaultTimeout(120000);
  page.on('pageerror',e=>report.errors.push(e.message));page.on('console',m=>{if(m.type()==='error')report.errors.push(m.text())});page.on('request',r=>{if(!r.url().startsWith(new URL(url).origin)&&!/^data:|^blob:/.test(r.url()))report.external.push(r.url())});
  await page.addInitScript(()=>{window.__windowWrites=[];const original=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){__windowWrites.push(k);return original.call(this,k,v)}});
  await page.addLocatorHandler(page.locator('#appreciationDialog:not([hidden])'),()=>page.locator('#closeAppreciation').click());
  await page.goto(url+'?decor=a');await page.waitForFunction(()=>houseBoot.ready&&houseViewer.bakedMaps[0]===219&&houseViewer.rebuiltAssets.texturesReady===13);
  assert(await page.locator('#sidebar').evaluate(e=>e.hidden));assert.equal(await page.evaluate(()=>houseViewer.daylight),'night');
  assert.equal(await page.evaluate(()=>JSON.stringify(houseBakeSource())),JSON.stringify(source));assert.deepEqual(await page.evaluate(()=>houseViewer.planLayout),layout);
  const geometry=await page.evaluate(()=>houseViewer.windowScheme),parts=geometry.parts;
  assert.equal(geometry.source.page,12);assert.equal(geometry.source.attachmentPage,8);assert.equal(geometry.platformEnclosures,false);
  assert.equal(parts.length,8);const lining=parts.find(p=>p.role==='interior-lining'),glass=parts.find(p=>p.role==='exterior-glass');
  close(lining.lo,0);close(lining.hi,.9);close(glass.lo,.05);close(glass.hi,2.3);close(lining.size[0],.12);close(lining.position[0],.03);close(glass.position[0],-.065);close(glass.size[2],2.35);
  const liningEdge=lining.position[0]-lining.size[0]/2;
  for(const part of parts.filter(p=>p.role!=='interior-lining'))assert(part.position[0]+part.size[0]/2<liningEdge,'exterior profile does not penetrate lining');
  for(const part of parts.filter(p=>p.role.includes('frame'))){assert(part.position[2]-part.size[2]/2>=3.5-1e-6&&part.position[2]+part.size[2]/2<=5.85+1e-6,'frame inside opening: no coplanar facade overlap');assert(part.lo>=.05&&part.hi<=2.3,'frame inside sill/head');}
  const verticals=parts.filter(p=>p.role==='vertical-frame'),rails=parts.filter(p=>p.role==='horizontal-frame');
  assert.equal(verticals.length,3);assert.equal(rails.length,3);
  // The dossier p12 after-elevation has a wide uninterrupted pane and a narrow
  // stacked column. Current west-facing layout mirrors the source east facade.
  const north=3.5,south=5.85,split=north+(south-north)/3;
  close(verticals.sort((a,b)=>a.position[2]-b.position[2])[1].position[2],split);
  const middle=rails.find(p=>p.lo>.1&&p.hi<2.2);assert(middle);
  close(middle.position[1],.9);close(middle.size[2],(south-north)/3);
  assert(middle.position[2]+middle.size[2]/2<=split+1e-6,'900mm rail only in north narrow column');
  assert(!verticals.some(p=>p.position[2]>split+.03&&p.position[2]<south-.03),'wide pane has no intermediate vertical frame');
  const states=[];
  for(const room of ['living','bath','master','second','balcony']){
   await page.evaluate(room=>houseViewer.captureView(room),room);await settle(page);
   assert.equal(await page.evaluate(()=>houseViewer.roofCoverage().gaps),0);
   assert(await page.evaluate(()=>houseViewer.walkClearance(houseViewer.camera[0],houseViewer.camera[2])));
  }
  for(const time of ['morning','noon','dusk','night']){
   await page.locator(`button[data-time=${time}]`).click();assert.equal(await page.locator('#showLights').isChecked(),time==='night');
   await page.evaluate(()=>houseViewer.captureView('living'));await settle(page);
   for(const on of [false,true]){
    await set(page,'showLights',on);await settle(page);
    const s=await page.evaluate(()=>({light:houseViewer.staticLighting,quality:houseViewer.renderQuality,maps:houseViewer.bakedMaps}));
    assert.equal(s.light.error,null);assert.equal(s.quality.reflectionError,null);assert.equal(s.light.irradianceBits,16);assert.deepEqual(s.maps,[219,219]);states.push({time,on,reflection:s.quality.reflectionSource});
   }
  }
  for(const mode of ['orbit','plan','walk']){await page.locator(`button[data-mode=${mode}]`).click();assert.equal(await page.evaluate(()=>houseViewer.mode),mode);}
  const doors=await page.evaluate(()=>houseViewer.doorMotion());assert(doors.every(d=>!d.collisions.length&&!d.sweepEnvelopeCollisions.length));
  assert((await page.evaluate(()=>houseViewer.doorClosure())).every(d=>d.gaps===0));
  assert((await page.evaluate(()=>houseViewer.decorDoorClearance())).every(d=>!d.collisions.length));
  assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);assert.deepEqual(await page.evaluate(()=>__windowWrites),[]);
  report.cases.push({...spec,geometry,roofGaps:0,states,doorMotion:'passed',doorClosure:'passed',furnitureClearance:'passed',allModes:'passed',writes:0,overflow:false});await context.close();
 }}finally{await browser.close()}
 assert.deepEqual(report.errors,[]);assert.deepEqual(report.external,[]);report.result='passed';
}finally{fs.writeFileSync(path.join(root,output),JSON.stringify(report,null,2)+'\n')}})().catch(e=>{console.error(e);process.exitCode=1});

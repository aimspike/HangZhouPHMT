/* Verify the current full-height glazing, removed sill wall and all viewer states. */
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
  await context.route(url+'*',async route=>{const response=await route.fetch();const s=await response.text();await route.fulfill({response,body:s.replace('window.houseViewer={','window.__windowGeometry={root,architecturalMeshes,colliders};window.houseViewer={')});});
  page.on('pageerror',e=>report.errors.push(e.message));page.on('console',m=>{if(m.type()==='error')report.errors.push(m.text())});page.on('request',r=>{if(!r.url().startsWith(new URL(url).origin)&&!/^data:|^blob:/.test(r.url()))report.external.push(r.url())});
  await page.addInitScript(()=>{window.__windowWrites=[];const original=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){__windowWrites.push(k);return original.call(this,k,v)}});
  await page.addLocatorHandler(page.locator('#appreciationDialog:not([hidden])'),()=>page.locator('#closeAppreciation').click());
  await page.goto(url+'?decor=a');await page.waitForFunction(()=>houseBoot.ready&&houseViewer.bakedMaps[0]===219&&houseViewer.rebuiltAssets.texturesReady===13);
  assert(await page.locator('#sidebar').evaluate(e=>e.hidden));assert.equal(await page.evaluate(()=>houseViewer.daylight),'night');
  assert.equal(await page.evaluate(()=>JSON.stringify(houseBakeSource())),JSON.stringify(source));assert.deepEqual(await page.evaluate(()=>houseViewer.planLayout),layout);
  const geometry=await page.evaluate(()=>houseViewer.windowScheme),parts=geometry.parts;
  assert.equal(geometry.source.page,12);assert.equal(geometry.source.attachmentPage,8);assert.equal(geometry.platformEnclosures,false);
  assert.equal(parts.length,7);assert(!parts.some(p=>p.role==='interior-lining'));
  const glass=parts.find(p=>p.role==='exterior-glass');
  close(glass.lo,-.0235);close(glass.hi,2.2);close(glass.position[0],-.065);close(glass.size[2],2.35);
  // Independent rays on the actual rendered scene catch a retained wall or decorative sill.
  const opening=await page.evaluate(()=>{const {root,colliders}=__windowGeometry;root.updateMatrixWorld(true);const meshes=[];root.traverse(m=>{if(!m.isMesh)return;let visible=true;for(let a=m;a&&a!==root;a=a.parent)visible&&=a.visible;if(visible)meshes.push(m)});let rays=0;const blocked=[];
   for(const z of [3.7,3.95,4.5,5.1,5.6])for(const y of [.2,.5,.75,.91,.93]){if(y===.91&&z<3.5+2.35/3)continue;const a=root.localToWorld(new THREE.Vector3(.11,y,z)),b=root.localToWorld(new THREE.Vector3(-.2,y,z)),r=new THREE.Raycaster(a,b.clone().sub(a).normalize(),0,a.distanceTo(b));const hits=r.intersectObjects(meshes,false).filter(h=>{const mats=Array.isArray(h.object.material)?h.object.material:[h.object.material],m=mats[h.face.materialIndex]||mats[0];return !m.transparent&&m.colorWrite!==false});rays++;if(hits.length)blocked.push({z,y,object:hits[0].object.name,role:hits[0].object.userData.windowRole||null});}
   for(const z of [3.7,3.95,4.5,5.1,5.6]){const a=root.localToWorld(new THREE.Vector3(.14,.035,z)),b=root.localToWorld(new THREE.Vector3(.075,.035,z)),r=new THREE.Raycaster(a,b.clone().sub(a).normalize(),0,a.distanceTo(b));const hits=r.intersectObjects(meshes,false).filter(h=>{const m=(Array.isArray(h.object.material)?h.object.material:[h.object.material])[h.face.materialIndex]||h.object.material;return !m.transparent&&m.colorWrite!==false});rays++;if(hits.length)blocked.push({z,y:.035,object:'residual skirting'});}
   return {rays,blocked,glassCollision:colliders.some(c=>Math.abs(c.minX+.09)<1e-5&&Math.abs(c.maxX+.04)<1e-5&&c.minZ===3.5&&Math.abs(c.maxZ-5.85)<1e-5)};});
  assert.deepEqual(opening.blocked,[],'no opaque wall or sill across lower glazing');assert(opening.glassCollision,'glass still blocks walking outside');
  for(const part of parts.filter(p=>p.role.includes('frame'))){assert(part.position[2]-part.size[2]/2>=3.5-1e-6&&part.position[2]+part.size[2]/2<=5.85+1e-6,'frame inside opening: no coplanar facade overlap');assert(part.lo>=-.0235&&part.hi<=2.2,'frame inside sill/head');}
  const junction=await page.evaluate(()=>{const {root}=__windowGeometry;root.updateMatrixWorld(true);const floor=[];root.traverse(m=>{if(m.isMesh&&m.userData.surface==='floor'&&!m.userData.floorFill)floor.push(m)});const heights=[],gaps=[];
   for(const z of [3.55,3.9,4.6,5.3,5.8])for(const x of [-.039,-.02,-.001,.001,.02,.05]){const a=root.localToWorld(new THREE.Vector3(x,.12,z)),b=root.localToWorld(new THREE.Vector3(x,-.1,z)),r=new THREE.Raycaster(a,b.clone().sub(a).normalize(),0,a.distanceTo(b)),hits=r.intersectObjects(floor,false);if(!hits.length)gaps.push({x,z});else heights.push(root.worldToLocal(hits[0].point.clone()).y);}
   const meshes=__windowGeometry.architecturalMeshes;const lower=meshes.filter(m=>m.userData.windowRole==='horizontal-frame').sort((a,b)=>a.userData.lo-b.userData.lo)[0];
   const returns=houseViewer.windowFloorJunction,mesh=floor.find(m=>m.userData.floorReturn),uv=mesh.geometry.attributes.uv,positions=mesh.geometry.attributes.position,normals=mesh.geometry.attributes.normal;let continuousUV=true;for(let i=0;i<uv.count;i++)if(normals.getY(i)>.5){const world=new THREE.Vector3().fromBufferAttribute(positions,i).applyMatrix4(mesh.matrix);if(Math.abs(uv.getX(i)-world.x)>1e-5||Math.abs(uv.getY(i)-world.z)>1e-5)continuousUV=false;}
   return {samples:heights.length,gaps,minHeight:Math.min(...heights),maxHeight:Math.max(...heights),frameTop:lower.userData.hi,returns,continuousUV};});
  assert.deepEqual(junction.gaps,[]);assert.equal(junction.samples,30);close(junction.minHeight,.0015);close(junction.maxHeight,.0015);close(junction.frameTop,.0015);assert(junction.continuousUV);assert(junction.returns[0].materialRooms.includes('living'));
  assert.equal(await page.locator('#storeyHeight').count(),0);assert.equal(await page.evaluate(()=>houseViewer.storeyHeight),3);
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
  report.cases.push({...spec,geometry,opening,junction,fixedStoreyHeight:3,roofGaps:0,states,doorMotion:'passed',doorClosure:'passed',furnitureClearance:'passed',allModes:'passed',writes:0,overflow:false});await context.close();
 }}finally{await browser.close()}
 assert.deepEqual(report.errors,[]);assert.deepEqual(report.external,[]);report.result='passed';
}finally{fs.writeFileSync(path.join(root,output),JSON.stringify(report,null,2)+'\n')}})().catch(e=>{console.error(e);process.exitCode=1});

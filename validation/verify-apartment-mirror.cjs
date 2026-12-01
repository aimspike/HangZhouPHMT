const fs=require('fs'),assert=require('assert/strict'),crypto=require('crypto'),{chromium,webkit}=require(process.env.PLAYWRIGHT_MODULE);
const base=process.env.HOUSE_URL||'http://127.0.0.1:8887/docs/',out='work/east-apartment/captures';fs.mkdirSync(out,{recursive:true});
const report={url:base,scope:'Real WebGL; desktop/mobile/WebKit simulation',cases:[],errors:[],external:[]};
const set=(p,id,v)=>p.locator('#'+id).evaluate((e,v)=>{e[e.type==='checkbox'?'checked':'value']=v;e.dispatchEvent(new Event(e.type==='checkbox'||e.tagName==='SELECT'?'change':'input',{bubbles:true}))},v);
(async()=>{try{for(const spec of [{id:'pc',width:1280,height:900},{id:'mobile',width:390,height:844,mobile:true},{id:'webkit',width:390,height:844,mobile:true,webkit:true}]){
 const b=await(spec.webkit?webkit:chromium).launch(spec.webkit?{headless:true}:{headless:true,executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',args:['--enable-unsafe-swiftshader']});try{
 const ctx=await b.newContext({viewport:{width:spec.width,height:spec.height},...(spec.mobile?{isMobile:true,hasTouch:true}:{})});
 await ctx.route(base+'*',async r=>{const response=await r.fetch();await r.fulfill({response,body:(await response.text()).replace('window.houseViewer={','window.__mirror={root,rooms,decor,doors,colliders};window.houseViewer={')})});
 const p=await ctx.newPage();p.setDefaultTimeout(120000);p.on('pageerror',e=>report.errors.push(e.message));p.on('console',m=>{if(m.type()==='error')report.errors.push(m.text())});p.on('request',r=>{if(!r.url().startsWith(new URL(base).origin)&&!/^(data:|blob:)/.test(r.url()))report.external.push(r.url())});
 await p.addInitScript(()=>{window.__writes=0;const f=Storage.prototype.setItem;Storage.prototype.setItem=function(...a){__writes++;return f.apply(this,a)}});
 await p.addLocatorHandler(p.locator('#appreciationDialog:not([hidden])'),()=>p.locator('#closeAppreciation').click());
 await p.goto(base+'?decor=a');await p.waitForFunction(()=>houseBoot.ready&&houseViewer.bakedMaps[0]===houseViewer.bakedMaps[1]&&houseViewer.rebuiltAssets.texturesReady===13);
 await p.locator('button[data-mode="walk"]').click();
 const c={id:spec.id,states:[],rooms:[]},original=await p.evaluate(()=>JSON.stringify(houseBakeSource())),solar=await p.evaluate(()=>HOUSE_SITE.presets);
 for(const side of ['west','east','west','east']){
  await set(p,'apartmentSide',side);await p.waitForFunction(()=>houseViewer.bakedMaps[0]===houseViewer.bakedMaps[1]);
  assert.equal(await p.evaluate(()=>JSON.stringify(houseBakeSource())),original);assert.deepEqual(await p.evaluate(()=>HOUSE_SITE.presets),solar);
  assert.equal(await p.evaluate(()=>houseViewer.roofCoverage().gaps),0);
  const door=await p.evaluate(()=>({closure:houseViewer.doorClosure(),motion:houseViewer.doorMotion(),decor:houseViewer.decorDoorClearance()}));
  c.doors=door;assert(door.closure.every(d=>!d.gaps),JSON.stringify({side,closure:door.closure}));assert(door.motion.every(d=>!d.collisions.length));assert(door.decor.every(d=>!d.collisions.length));
 }
 await p.locator('button[data-mode="walk"]').click();
 for(const side of ['west','east']){await set(p,'apartmentSide',side);
  for(const room of ['living','dining','kitchen','study','bath','storage','master','second','balcony']){
   await p.evaluate(id=>houseViewer.selectRoom(id),room);await p.waitForFunction(()=>houseViewer.staticLighting.enabled&&houseViewer.renderQuality.probeReady);
   const state=await p.evaluate(()=>({side:houseViewer.apartmentSide,cam:houseViewer.camera,ready:houseViewer.bakedMaps,lighting:houseViewer.staticLighting,clear:houseViewer.walkClearance(houseViewer.camera[0],houseViewer.camera[2])}));
   assert.equal(state.lighting.side,side);assert(state.clear,room+' walk');c.rooms.push({side,room,...state});
   if(room==='living'||room==='master')await p.locator('canvas').first().screenshot({path:out+'/'+spec.id+'-'+side+'-'+room+'-night.png'});
  }
  await p.evaluate(()=>houseViewer.selectRoom('living'));
  for(const time of ['morning','noon','dusk','night']){await p.locator('button[data-time="'+time+'"]').click();await p.waitForFunction(()=>houseViewer.staticLighting.enabled&&houseViewer.renderQuality.probeReady);const state=await p.evaluate(()=>({time:houseViewer.daylight,side:houseViewer.staticLighting.side,lighting:houseViewer.staticLighting,reflection:houseViewer.renderQuality,exposure:houseViewer.autoExposure}));assert.equal(state.side,side);assert.equal(state.time,time);assert(!state.lighting.error);assert(!state.reflection.reflectionError);c.states.push(state);if(time==='noon')await p.locator('canvas').first().screenshot({path:out+'/'+spec.id+'-'+side+'-living-noon.png'});}
 }
 assert.equal(await p.evaluate(()=>__writes),0);assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));report.cases.push(c);console.log(spec.id,'mirror passed');
 await ctx.close();}finally{await b.close()}
 }assert.deepEqual(report.errors,[]);assert.deepEqual(report.external,[]);report.result='passed';
 }finally{fs.writeFileSync(process.env.MIRROR_REPORT||'validation/apartment-mirror.json',JSON.stringify(report,null,2)+'\n')}})().catch(e=>{console.error(e);process.exit(1)});


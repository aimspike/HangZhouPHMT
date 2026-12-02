const fs=require('fs'),assert=require('assert/strict'),crypto=require('crypto'),{chromium,webkit}=require(process.env.PLAYWRIGHT_MODULE);
const base=process.env.HOUSE_URL||'http://127.0.0.1:8887/docs/',out=process.env.APARTMENT_CAPTURES||'work/apartments-final';fs.mkdirSync(out,{recursive:true});
const report={url:base,scope:'Actual WebGL1, phone/WeChat UA and Windows WebKit simulated',cases:[],errors:[],external:[]};
const set=(p,id,v)=>p.locator('#'+id).evaluate((e,v)=>{e[e.type==='checkbox'?'checked':'value']=v;e.dispatchEvent(new Event(e.type==='checkbox'||e.tagName==='SELECT'?'change':'input',{bubbles:true}))},v);
const ready=async p=>{await p.waitForFunction(()=>window.houseBoot?.ready&&window.houseViewer&&houseViewer.bakedMaps[0]>0&&houseViewer.bakedMaps[0]===houseViewer.bakedMaps[1]&&houseViewer.rebuiltAssets.texturesReady===houseViewer.rebuiltAssets.texturesExpected);};
const settle=async p=>{try{await p.waitForFunction(()=>houseViewer.staticLighting.enabled&&(houseViewer.renderQuality.effective==='light'||houseViewer.renderQuality.probeReady));}catch(error){console.error('Unsettled state',await p.evaluate(()=>({boot:{...houseBoot},static:houseViewer.staticLighting,quality:houseViewer.renderQuality,doors:houseViewer.doors,maps:houseViewer.bakedMaps})));throw error;}};
(async()=>{try{for(const spec of [{id:'pc',width:1280,height:900},{id:'mobile',width:390,height:844,mobile:true},{id:'compact',width:320,height:740,mobile:true},{id:'webkit',width:390,height:844,mobile:true,webkit:true},{id:'fallback',width:740,height:360,mobile:true,fallback:true}].filter(s=>!process.env.APARTMENT_SPECS||process.env.APARTMENT_SPECS.split(',').includes(s.id))){
 const b=await(spec.webkit?webkit:chromium).launch(spec.webkit?{headless:true}:{headless:true,executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',args:['--enable-unsafe-swiftshader']});try{
 for(const family of (process.env.APARTMENT_FAMILIES||'b,c').split(',')){
  const ctx=await b.newContext({viewport:{width:spec.width,height:spec.height},...(spec.mobile?{isMobile:true,hasTouch:true,userAgent:'Mozilla/5.0 Mobile Chrome/120 MicroMessenger/8.0.50'}:{})});
  if(spec.fallback)await ctx.addInitScript(()=>{const f=WebGLRenderingContext.prototype.getExtension;WebGLRenderingContext.prototype.getExtension=function(name){return /WEBGL_depth_texture|OES_texture_half_float|EXT_color_buffer_half_float|ANGLE_instanced_arrays/i.test(name)?null:f.call(this,name)}});
  const prefix=base.includes('/preview/main/')?'house89a.preview.main.settings.v1.':'house89a.settings.v1.';
  await ctx.addInitScript(prefix=>{localStorage.setItem(prefix+'guest',JSON.stringify({payload:{schema:1,decor:{preset:'a'},doors:[{id:'master',open:false}],finishes:{living:{wall:{material:'tile',color:'#ff0000'}}},controls:{floorLevel:60,storeyHeight:3.5,totalFloors:70}}}));window.__writes=0;const f=Storage.prototype.setItem;Storage.prototype.setItem=function(...a){__writes++;return f.apply(this,a)}},prefix);
  const p=await ctx.newPage();p.setDefaultTimeout(120000);p.on('pageerror',e=>report.errors.push(e.message));p.on('console',m=>{if(m.type()==='error')report.errors.push(m.text())});p.on('request',r=>{if(!r.url().startsWith(new URL(base).origin)&&!/^(data:|blob:|file:)/.test(r.url()))report.external.push(r.url())});
  await p.addLocatorHandler(p.locator('#appreciationDialog:not([hidden])'),()=>p.locator('#closeAppreciation').click());await p.goto(base+'apartments/'+family+'/?decor=a');await ready(p);
  assert.equal(await p.locator('#apartmentFamily').inputValue(),family);assert.equal(await p.evaluate(()=>houseViewer.floor),18);assert.equal(await p.evaluate(()=>houseViewer.storeyHeight),3);assert.equal(await p.evaluate(()=>houseViewer.roofCoverage().gaps),0);
  const source=JSON.stringify(JSON.parse(fs.readFileSync('src/apartments/'+family+'/bake-source.json')));assert.equal(await p.evaluate(()=>JSON.stringify(houseBakeSource())),source);
  const c={viewport:spec.id,family,states:[],rooms:[],doorTests:[]};
  await p.locator('button[data-mode="walk"]').click();
  for(const side of ['west','east']){await set(p,'apartmentSide',side);await ready(p);await settle(p);
   const doors=await p.evaluate(()=>({closure:houseViewer.doorClosure(),furnishings:houseViewer.decorDoorClearance()}));assert(doors.closure.every(v=>!v.gaps));assert(doors.furnishings.every(v=>!v.collisions.length));c.doorTests.push({side,...doors});
   for(const layout of ['a','bare']){await set(p,'decorPreset',layout);
    for(const time of ['morning','noon','dusk','night']){await p.locator('button[data-time="'+time+'"]').click();for(const lamps of time==='night'?[true]:[false,true]){await set(p,'showLights',lamps);await settle(p);const s=await p.evaluate(()=>({side:houseViewer.staticLighting.side,time:houseViewer.daylight,static:houseViewer.staticLighting,quality:houseViewer.renderQuality,exposure:houseViewer.autoExposure,maps:houseViewer.bakedMaps,solar:houseViewer.solar}));assert.equal(s.side,side);assert(!s.static.error);assert(!s.quality.reflectionError);c.states.push({side,layout,time,lamps,...s});}}
   }
   await set(p,'decorPreset','a');await p.locator('button[data-time="noon"]').click();
   const rooms=await p.evaluate(()=>HOUSE_APARTMENT.rooms.filter(r=>!r.id.startsWith('equipment')).map(r=>r.id));
   for(const room of rooms){await p.evaluate(id=>houseViewer.selectRoom(id),room);await settle(p);const v=await p.evaluate(()=>({camera:houseViewer.camera,clear:houseViewer.walkClearance(houseViewer.camera[0],houseViewer.camera[2])}));assert(v.clear,family+' '+room+' '+side);c.rooms.push({side,room,...v});if(['living','kitchen','bath','master','second','balcony'].includes(room)&&spec.id!=='compact')await p.screenshot({path:out+'/'+spec.id+'-'+family+'-'+side+'-'+room+'.png'});}
   assert.equal(await p.evaluate(()=>houseViewer.roofCoverage().gaps),0);assert.equal(await p.evaluate(()=>JSON.stringify(houseBakeSource())),source);
  }
  for(const mode of ['orbit','plan','walk']){await p.locator('button[data-mode="'+mode+'"]').click();assert.equal(await p.evaluate(()=>houseViewer.mode),mode);}
  for(const building of ['1','4']){await set(p,'siteBuilding',building);assert.equal(await p.evaluate(()=>houseViewer.environment.selectedBuilding),building);assert.equal(await p.evaluate(()=>houseViewer.building.totalFloors),24);}
  assert.equal(await p.evaluate(()=>__writes),0);assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));assert.equal(await p.locator('#settingsStorage').count(),0);
  // Navigation must retain the chosen decor, mirror and building without storage.
  await set(p,'apartmentFamily',family==='b'?'c':'a');await p.waitForURL(family==='b'?'**/apartments/c/**':url=>!url.pathname.includes('/apartments/'));await ready(p);assert.equal(await p.locator('#apartmentFamily').inputValue(),family==='b'?'c':'a');assert.equal(await p.locator('#apartmentSide').inputValue(),'east');
  c.navigation=true;report.cases.push(c);console.log(spec.id,family,'passed');await ctx.close();
 }
 }finally{await b.close()}
 }assert.deepEqual(report.errors,[]);assert.deepEqual(report.external,[]);report.result='passed';
 }finally{fs.writeFileSync(process.env.APARTMENT_REPORT||'validation/apartment-families.json',JSON.stringify(report,null,2)+'\n')}})().catch(e=>{console.error(e);process.exit(1)});

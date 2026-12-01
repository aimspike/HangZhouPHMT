const fs=require('fs'),{chromium}=require(process.env.PLAYWRIGHT_MODULE);
(async()=>{const b=await chromium.launch({headless:true,executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',args:['--enable-unsafe-swiftshader']});try{for(const f of ['b','c']){
 const ctx=await b.newContext({viewport:{width:1280,height:900}}),url='http://127.0.0.1:8887/work/apartment-preview/'+f+'/';
 await ctx.route(url+'*',async r=>{const response=await r.fetch();let html=await response.text();html=html.replace('return {segments,validateFurnishings','return {testItems:items,testPose:pose,segments,validateFurnishings').replace('window.houseViewer={','window.__family={root,rooms,doors,architecturalMeshes,decor};window.houseViewer={');await r.fulfill({response,body:html})});
 const p=await ctx.newPage(),errors=[];p.on('pageerror',e=>errors.push(e.message));p.on('console',m=>{if(m.type()==='error')errors.push(m.text().slice(0,500))});await p.addLocatorHandler(p.locator('#appreciationDialog:not([hidden])'),()=>p.locator('#closeAppreciation').click());await p.goto(url+'?decor=a');await p.waitForFunction(()=>houseBoot.ready);await p.locator('button[data-mode="walk"]').click();
 const result=await p.evaluate(()=>{const {root,rooms,doors,architecturalMeshes}=__family,report={closure:houseViewer.doorClosure(),furnishings:houseViewer.decorDoorClearance(),roof:houseViewer.roofCoverage(),hinged:[],views:[],connectivity:[]};
 const walls=architecturalMeshes.filter(m=>m.userData.surface==='wall').map(m=>({id:m.userData.wallId,box:new THREE.Box3().setFromObject(m).expandByScalar(-.003)}));
 for(const i of doors.testItems){const collisions=new Set();for(let step=0;step<=24;step++){doors.testPose(i,step/24);root.updateMatrixWorld(true);i.hinge.traverse(m=>{if(!m.isMesh)return;const b=new THREE.Box3().setFromObject(m).expandByScalar(-.003);for(const w of walls)if(w.box.intersectsBox(b))collisions.add(w.id)})}report.hinged.push({id:i.id,collisions:[...collisions]});doors.testPose(i);}
 root.updateMatrixWorld(true);for(const r of rooms.filter(r=>!r.id.startsWith('equipment'))){houseViewer.selectRoom(r.id);const p=houseViewer.camera;report.views.push({id:r.id,position:p,clear:houseViewer.walkClearance(p[0],p[2])});}
 const {width,depth,offset:[ox,oz]}=HOUSE_APARTMENT,step=.08,nx=Math.ceil(width/step),nz=Math.ceil(depth/step),cells=new Uint8Array(nx*nz),index=(x,z)=>z*nx+x;
 for(let z=0;z<nz;z++)for(let x=0;x<nx;x++)cells[index(x,z)]=houseViewer.walkClearance(ox+(x+.5)*step-3.1,oz+(z+.5)*step-6.25)?1:0;
 const start=report.views.find(v=>v.id==='living').position,ix=Math.floor((start[0]+3.1-ox)/step),iz=Math.floor((start[2]+6.25-oz)/step),queue=[[ix,iz]];cells[index(ix,iz)]=2;
 for(let q=0;q<queue.length;q++){const [x,z]=queue[q];for(const [dx,dz] of [[1,0],[-1,0],[0,1],[0,-1]]){const a=x+dx,b=z+dz;if(a<0||a>=nx||b<0||b>=nz)continue;const i=index(a,b);if(cells[i]===1){cells[i]=2;queue.push([a,b])}}}
 for(const v of report.views){const x=Math.floor((v.position[0]+3.1-ox)/step),z=Math.floor((v.position[2]+6.25-oz)/step);report.connectivity.push({id:v.id,reachable:cells[index(x,z)]===2});}
 report.grid={nx,nz,step,cells:Array.from(cells)};
 const paths=HOUSE_APARTMENT.id==='b'?[[6.8,4.15,6.8,5.9],[6.8,5.9,8,5.9],[8,5.9,8,5.8]]:[[5.3,2.2,5.3,1.3],[5.3,1.3,3.75,1.3],[3.75,1.3,3.75,1.5]];report.pathDebug=[];
 for(const [x,z,xx,zz] of paths)for(let i=0;i<=20;i++){const px=x+(xx-x)*i/20+ox-3.1,pz=z+(zz-z)*i/20+oz-6.25;if(!houseViewer.walkClearance(px,pz))report.pathDebug.push({x:px+3.1-ox,z:pz+6.25-oz,door:doors.clearAt(px,pz),decor:__family.decor.clearAt(px,pz)});}
 return report;});
 fs.writeFileSync('work/apartment-preview/'+f+'/geometry.json',JSON.stringify({errors,...result},null,2));console.log(f,JSON.stringify({errors,hinged:result.hinged,views:result.views.filter(v=>!v.clear),connectivity:result.connectivity.filter(v=>!v.reachable),furniture:result.furnishings.filter(v=>v.collisions.length)}));
 await p.locator('button[data-mode="orbit"]').click();await p.screenshot({path:'work/apartment-preview/'+f+'/overview.png'});await ctx.close();
 }}finally{await b.close()}})().catch(e=>{console.error(e);process.exit(1)});

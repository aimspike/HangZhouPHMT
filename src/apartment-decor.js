/* B/C furniture layouts use the same authored metric assets as 89A. */
function createApartmentDecor(options){
 const {root,renderer,rooms,finishes,apartment,assets}=options,$=id=>document.getElementById(id),[ox,oz]=apartment.offset;
 const group=new THREE.Group();group.name='家装预设 A';root.add(group);
 const layers={},materials={},items=[],mounting=[];let built=false,preset='bare',mode='orbit',bareFinishes=null,aFinishes=null,parts=0;
 const palette={wood:'#96704e',oak:'#bc936b',cream:'#eee6d8',white:'#f4f0e7',navy:'#2e3c4b',blue:'#45576d',linen:'#c3b8a6',mustard:'#b3a05e',rug:'#c6bfb1',black:'#252b2d',steel:'#a4aaa7',orange:'#b95d30',green:'#617260',tile:'#c5bfb2',stone:'#ddd5c4',glow:'#fff0d0',mirror:'#839ba0',red:'#944e39',chrome:'#b9bdbb',seam:'#596975',ceramic:'#dcd4bf',brass:'#8d7652',leaf:'#546b47',soil:'#403b32',applianceIvory:'#eeeade',porcelain:'#f2f0e9',applianceWhite:'#f1f0e9',graphite:'#24282b',smokeGlass:'#19282d',showerGlass:'#c5d7d4',stainless:'#b7bfba',silicone:'#c9c2b8'};
 function material(name,room){const key=room+'-'+name;if(materials[key])return materials[key];const fabric=['navy','blue','linen','mustard','rug'].includes(name),metal=['steel','brass','chrome','stainless'].includes(name),wood=['wood','oak'].includes(name),texture=wood?'wood':fabric?(name==='navy'?'fabric':'fabric_plain'):name==='stone'?'stone':null;
  const m=new THREE.MeshStandardMaterial({color:new THREE.Color(palette[name]||palette.cream).convertSRGBToLinear(),roughness:fabric?.93:wood?.46:name==='porcelain'?.24:metal?.32:.68,metalness:metal?.82:0});
  if(texture){const t=assets.maps(texture);m.map=t.color;m.normalMap=fabric?null:t.normal;m.normalScale.set(.12,.12);m.roughnessMap=t.roughness;}
  if(name==='applianceIvory')m.roughness=.78;
  if(name==='showerGlass'){m.transparent=true;m.opacity=.13;m.depthWrite=false;m.roughness=.08;}
  m.userData.houseMaterial=name;m.userData.houseReflectionStrength=fabric?.03:metal?.7:name==='porcelain'?.3:.16;options.shade(m,room);materials[key]=m;return m;
 }
 function layer(room,kind='furniture'){const key=room+'-'+kind;if(!layers[key]){const g=new THREE.Group();g.name=key;g.userData.layer=kind;group.add(g);layers[key]=g;}return layers[key];}
 function bounds(node){root.updateMatrixWorld(true);return new THREE.Box3().setFromObject(node).applyMatrix4(root.matrixWorld.clone().invert());}
 function add(id,room,model,rect,angle=0,height=null,y=.0015,blocking=true){
  const g=new THREE.Group();g.name=id;layer(room).add(g);const meshes=assets.add(model,g,n=>material(n,room));if(!meshes)throw Error('Missing furniture '+model);const inner=meshes[0].parent;
  if(model==='shower'){
   // The north side contains the real bathroom window. Mount the fixture set
   // on the west solid wall, while retaining the south-facing glass entrance.
   const fixtureNames=new Set(['shower pipe wall rosette','rain shower riser','overhead rain shower','rain head silicone nozzle','thermostatic mixer body','mixer end control','hand shower hose','hand shower handle','hand shower head','hand shower wall clip','wall soap shelf','shelf mounting bracket','shower bottle','bottle pump']);
   const matrix=new THREE.Matrix4().makeScale(.78/rect[2],1,.819/rect[3]).multiply(new THREE.Matrix4().makeRotationY(Math.PI/2));matrix.setPosition(-.39+.4*.78/rect[2],0,.08);
   const normal=new THREE.Matrix3().getNormalMatrix(matrix);
   for(const mesh of meshes){mesh.geometry=mesh.geometry.clone();const geometry=mesh.geometry,vertices=new Set(),enclosure=new Set(),omit=new Set();for(const part of mesh.userData.houseParts||[]){const name=part.name.split(' / ').pop().replace(/\.\d+$/,'');for(let i=part.start;i<part.start+part.count;i++){const index=geometry.index?geometry.index.getX(i):i;if(fixtureNames.has(name))vertices.add(index);else if(apartment.id==='b')enclosure.add(index);if(apartment.id==='c'&&name==='8 mm fixed side glass')omit.add(i);}}
    // B occupies the north-west corner: the east side needs glass, while the
    // west wall carries the fixture. Mirror the enclosure without mirroring
    // its independently fitted plumbing. C spans between two solid side walls.
    if(enclosure.size){for(const i of enclosure){geometry.attributes.position.setX(i,-geometry.attributes.position.getX(i));geometry.attributes.normal.setX(i,-geometry.attributes.normal.getX(i));}const indices=geometry.index.array;for(let i=0;i<indices.length;i+=3)if(enclosure.has(indices[i])&&enclosure.has(indices[i+1])&&enclosure.has(indices[i+2]))[indices[i+1],indices[i+2]]=[indices[i+2],indices[i+1]];}
    for(const i of vertices){const p=new THREE.Vector3().fromBufferAttribute(geometry.attributes.position,i).applyMatrix4(matrix),n=new THREE.Vector3().fromBufferAttribute(geometry.attributes.normal,i).applyMatrix3(normal).normalize();geometry.attributes.position.setXYZ(i,p.x,p.y,p.z);geometry.attributes.normal.setXYZ(i,n.x,n.y,n.z);}if(omit.size){let start=0;mesh.userData.houseParts=(mesh.userData.houseParts||[]).map(part=>{let count=0;for(let i=part.start;i<part.start+part.count;i++)if(!omit.has(i))count++;const value={...part,start,count};start+=count;return value;}).filter(p=>p.count);geometry.setIndex(Array.from(geometry.index.array).filter((_,i)=>!omit.has(i)));}geometry.attributes.position.needsUpdate=geometry.attributes.normal.needsUpdate=true;geometry.computeBoundingBox();geometry.computeBoundingSphere();}
  }
  inner.rotation.y=angle;root.updateMatrixWorld(true);
  const box=new THREE.Box3().setFromObject(g).applyMatrix4(root.matrixWorld.clone().invert()),size=box.getSize(new THREE.Vector3()),center=box.getCenter(new THREE.Vector3());
  // Centre the rotated bounds, so asymmetric backs/handles cannot shift the
  // authored mounting rectangle after a 90-degree turn.
  inner.position.set(-center.x,-box.min.y,-center.z);g.scale.set(rect[2]/size.x,height?height/size.y:1,rect[3]/size.z);g.position.set(rect[0]+rect[2]/2+ox,y,rect[1]+rect[3]/2+oz);root.updateMatrixWorld(true);
  const b=bounds(g),item={id,room,min:b.min.toArray(),max:b.max.toArray(),blocking};
  if(model==='balcony-vanity'){
   // B/C balcony sides are low guards, so tall storage and the mirror must
   // belong to a floor-standing cabinet, not hang from an absent upper wall.
   const support=new THREE.Group();support.name='floor-standing vanity rear frame';g.add(support);
   const backAxis=Math.abs(Math.sin(angle))>.5?'x':'z',across=backAxis==='x'?'z':'x',side=Math.sign(backAxis==='x'?Math.sin(angle):Math.cos(angle)),depth=.024/g.scale[backAxis],width=.024/g.scale[across],back=side*(size[backAxis]/2-depth/2-.002/g.scale[backAxis]);
   const piece=(x,y,z,w,h,d)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),material('oak',room));m.position.set(x,y,z);m.name='vanity structural rear frame';m.castShadow=m.receiveShadow=true;support.add(m);};
   const frame=(u,y,w,h)=>backAxis==='x'?piece(back,y,u,depth,h,w):piece(u,y,back,w,h,depth);
   const top=2.222,bottom=.118;for(const u of [-size[across]/2+width/2,size[across]/2-width/2])frame(u,(top+bottom)/2,width,top-bottom);
   for(const y of [.137,.75,1.84,2.208])frame(0,y,size[across]-width*2,.028);
   item.support='floor-standing cabinet rear frame';
  }
  if(apartment.id==='c'&&model==='chair')item.frontDirection=[-Math.sin(angle),0,-Math.cos(angle)];
  if(model==='shower'){
   const mounts=new THREE.Box3(),inverse=root.matrixWorld.clone().invert();for(const mesh of meshes)for(const part of mesh.userData.houseParts||[])if(part.name.split(' / ').pop().replace(/\.\d+$/,'')==='shower pipe wall rosette'){const geometry=mesh.geometry,matrix=inverse.clone().multiply(mesh.matrixWorld);for(let i=part.start;i<part.start+part.count;i++){const index=geometry.index?geometry.index.getX(i):i;mounts.expandByPoint(new THREE.Vector3().fromBufferAttribute(geometry.attributes.position,index).applyMatrix4(matrix));}}
   item.fixtureMounts={min:mounts.min.toArray(),max:mounts.max.toArray()};
  }
  if(apartment.id==='c'&&['sofa','toilet'].includes(model)){
   item.frontDirection=model==='sofa'?[-Math.sin(angle),0,-Math.cos(angle)]:[Math.sin(angle),0,Math.cos(angle)];
   const back=new THREE.Box3(),inverse=root.matrixWorld.clone().invert();
   for(const mesh of meshes)for(const part of mesh.userData.houseParts||[])if(model==='sofa'?part.name.endsWith(' / compressed back cushion'):part.name.endsWith(' / one piece cistern')){const geometry=mesh.geometry,matrix=inverse.clone().multiply(mesh.matrixWorld);for(let i=part.start;i<part.start+part.count;i++){const index=geometry.index?geometry.index.getX(i):i;back.expandByPoint(new THREE.Vector3().fromBufferAttribute(geometry.attributes.position,index).applyMatrix4(matrix));}}
   item.backSurface={min:back.min.toArray(),max:back.max.toArray()};
  }
  if(model==='master-bed'||model==='second-bed'){
   // Record the actual upholstered headboard vertices, rather than assuming
   // the whole bed's bounding edge is its head. Retain this before merging.
   const head=new THREE.Box3(),inverse=root.matrixWorld.clone().invert();
   for(const mesh of meshes)for(const part of mesh.userData.houseParts||[])if(part.name.endsWith(' / upholstered headboard')){const geometry=mesh.geometry,matrix=inverse.clone().multiply(mesh.matrixWorld);for(let i=part.start;i<part.start+part.count;i++){const index=geometry.index?geometry.index.getX(i):i;head.expandByPoint(new THREE.Vector3().fromBufferAttribute(geometry.attributes.position,index).applyMatrix4(matrix));}}
   item.headboard={min:head.min.toArray(),max:head.max.toArray(),direction:[-Math.sin(angle),0,-Math.cos(angle)]};
  }
  items.push(item);parts+=meshes.length;return g;
 }
 function box(id,room,rect,y,h,name='wood',kind='furniture',blocking=false){const m=new THREE.Mesh(new THREE.BoxGeometry(rect[2],h,rect[3]),material(name,room));m.name=id;m.position.set(ox+rect[0]+rect[2]/2,y+h/2,oz+rect[1]+rect[3]/2);m.castShadow=m.receiveShadow=true;layer(room,kind).add(m);parts++;if(blocking){const b=bounds(m);items.push({id,room,min:b.min.toArray(),max:b.max.toArray(),blocking});}return m;}
 function tv(room,x,z,w,angle,y=.77){const g=new THREE.Group();g.name='table supported television';layer(room,'wall').add(g);g.position.set(x+ox,y,z+oz);g.rotation.y=angle;const body=new THREE.Mesh(new THREE.BoxGeometry(w,.7,.045),material('black',room));body.position.y=.35;g.add(body);const screen=new THREE.Mesh(new THREE.BoxGeometry(w-.035,.665,.002),material('smokeGlass',room));screen.position.set(0,.35,.0235);g.add(screen);
  const top=items.find(i=>i.id==='tv-console').max[1]-y;
  for(const [name,cy,width,height,depth] of [['television pedestal foot',top+.009,.40,.018,.18],['television pedestal stem',(top+.018+.05)/2,.06,.05-top-.018,.035]]){const m=new THREE.Mesh(new THREE.BoxGeometry(width,height,depth),material('black',room));m.name=name;m.position.set(0,cy,name.endsWith('foot')?.07:0);m.castShadow=m.receiveShadow=true;g.add(m);}parts+=4;}
 function shelves(room,x,z,w,d){for(let i=0;i<6;i++)box('rack-shelf-'+i,room,[x,z,w,d],.20+i*.43,.018,'oak');for(const a of [x,x+w-.024])for(const b of [z,z+d-.024])box('rack-post',room,[a,b,.024,.024],.0015,2.43,'steel');}
 function faucet(x,z,angle){
  const g=new THREE.Group();g.name='kitchen mixer';g.position.set(x+ox,0,z+oz);g.rotation.y=angle;layer('kitchen').add(g);
  const put=(geometry,p)=>{const m=new THREE.Mesh(geometry,material('stainless','kitchen'));m.position.set(...p);m.castShadow=m.receiveShadow=true;g.add(m);parts++;return m;};
  put(new THREE.CylinderGeometry(.024,.024,.04,24),[0,.958,0]);
  const curve=new THREE.CatmullRomCurve3([[0,.958,0],[0,1.145,0],[0,1.195,.04],[0,1.195,.22],[0,1.16,.265]].map(p=>new THREE.Vector3(...p))),geometry=closeHouseTubeGeometry(new THREE.TubeGeometry(curve,40,.012,12,false));put(geometry,[0,0,0]);
  put(new THREE.CylinderGeometry(.012,.012,.014,24),[0,1.154,.265]);put(new THREE.BoxGeometry(.04,.012,.016),[.03,1.005,0]);
 }
 function hood(x,z,angle){
  const g=new THREE.Group();g.name='wall mounted extractor hood';g.position.set(x+ox,0,z+oz);g.rotation.y=angle;layer('kitchen','wall').add(g);
  const put=(p,size,name)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(...size),material(name,'kitchen'));m.position.set(...p);m.castShadow=m.receiveShadow=true;g.add(m);parts++;};
  put([0,1.69,.205],[.70,.11,.41],'graphite');put([0,1.754,.205],[.70,.018,.41],'steel');put([0,2.12,.09],[.28,.70,.18],'steel');
  put([0,1.675,.414],[.66,.052,.008],'smokeGlass');put([.23,1.68,.419],[.07,.009,.002],'cream');
  for(const a of [-.17,.17]){put([a,1.63,.205],[.28,.008,.29],'stainless');for(let i=0;i<7;i++)put([a-.108+i*.036,1.624,.205],[.005,.004,.24],'graphite');}
 }
 function hob(x,z,angle){
  const g=new THREE.Group();g.name='kitchen two burner hob';g.position.set(x+ox,0,z+oz);g.rotation.y=angle;layer('kitchen').add(g);
  const put=(geometry,p,name)=>{const m=new THREE.Mesh(geometry,material(name,'kitchen'));m.position.set(...p);m.castShadow=m.receiveShadow=true;g.add(m);parts++;return m;};
  put(new THREE.BoxGeometry(.70,.018,.40),[0,.948,.205],'graphite');
  for(const cx of [-.18,.18]){const ring=put(new THREE.TorusGeometry(.071,.007,8,40),[cx,.973,.205],'steel');ring.rotation.x=-Math.PI/2;put(new THREE.CylinderGeometry(.04,.04,.012,32),[cx,.966,.205],'black');for(const dz of [-.08,.08])put(new THREE.BoxGeometry(.13,.018,.015),[cx,.965,.205+dz],'steel');}
  for(const cx of [-.055,.055])put(new THREE.CylinderGeometry(.014,.014,.018,24),[cx,.967,.365],'black');
 }
 function curtains(room,x,z,span,angle=0){
  const parent=new THREE.Group();parent.position.set(x+ox,0,z+oz);parent.rotation.y=angle;layer(room,'wall').add(parent);
  for(const side of [-1,1]){const nx=32,ny=8,w=.32,h=2.66,t=.002,p=[],uv=[],indices=[],stride=nx+1,face=stride*(ny+1);
   for(let s=0;s<2;s++)for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++){const u=i/nx,v=j/ny;p.push(side*(span/2-.08)+(u-.5)*w,.035+v*h,.035*Math.cos(u*Math.PI*8)+(s?-.5:.5)*t);uv.push(u*w,v*h);}
   for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const a=j*stride+i,b=a+1,c=a+stride,d=c+1;indices.push(a,b,c,b,d,c,a+face,c+face,b+face,b+face,c+face,d+face);}
   const edge=[];for(let i=0;i<nx;i++)edge.push(i);for(let j=0;j<ny;j++)edge.push(j*stride+nx);for(let i=nx;i>0;i--)edge.push(ny*stride+i);for(let j=ny;j>0;j--)edge.push(j*stride);
   for(let i=0;i<edge.length;i++){const a=edge[i],b=edge[(i+1)%edge.length];indices.push(a,b+face,b,a,a+face,b+face);}
   const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));g.setIndex(indices);g.computeVertexNormals();const m=new THREE.Mesh(g,material('linen',room));m.castShadow=m.receiveShadow=true;parent.add(m);parts++;
  }
 }
 function bench(room,x,z,w,d,back='north'){
  box('dining-bench-base',room,[x,z,w,d],.0015,.39,'oak','furniture',true);
  box('dining-bench-seat',room,[x,z,w,d],.3915,.07,'linen');
  box('dining-bench-back',room,back==='west'?[x,z,.055,d]:[x,z,w,.055],.4615,.37,'linen');
 }
 function compactSecondWardrobe(){
  // The short west-wall cabinet has full hanging depth. Its doors face the
  // open north aisle instead of opening into the side of the bed.
  const x=ox+3.285,z=oz+5.785,w=.76,d=.58,h=2.40;
  const parent=new THREE.Group();parent.name='second-wardrobe';layer('second').add(parent);
  const put=(name,c,size,finish='cream',node=parent)=>{const m=new THREE.Mesh(new THREE.BoxGeometry(...size),material(finish,'second'));m.name=name;m.position.set(...c);m.castShadow=m.receiveShadow=true;node.add(m);parts++;return m;};
  put('wardrobe recessed plinth',[x+.265,.065,z+w/2],[.49,.13,w-.04],'black');
  put('wardrobe wall backing',[x+.006,h/2,z+w/2],[.012,h,w-.036]);
  for(const a of [z+.009,z+w-.009])put('wardrobe end panel',[x+.274,h/2,a],[.548,h,.018]);
  // Recessed fixed stiles close the hinge-side reveals. They terminate before
  // the shelves and stay behind the moving leaf/hardware envelope.
  for(const a of [z+.0315,z+w-.0315])put('wardrobe recessed face stile',[x+.527,1.265,a],[.018,2.23,.027]);
  for(const y of [.14,h-.009])put('wardrobe horizontal panel',[x+.280,y,z+w/2],[.536,.018,w-.036]);
  put('wardrobe upper shelf',[x+.280,1.94,z+w/2],[.536,.018,w-.090],'oak');
  put('wardrobe hanging rail',[x+.290,1.82,z+w/2],[.018,.018,w-.05],'brass');
  const leaves=[];
  for(let i=0;i<2;i++){
   const a=z+.045+i*(w-.090)/2,b=z+.045+(i+1)*(w-.090)/2-.003;
   const leaf=new THREE.Group();leaf.name='wardrobe hinged leaf '+i;parent.add(leaf);
   put('wardrobe panel door',[x+.558,1.265,(a+b)/2],[.018,2.23,b-a],'cream',leaf);
   const handleZ=i===0?b-.032:a+.032;
   put('wardrobe brass handle',[x+.574,1.16,handleZ],[.012,.28,.008],'brass',leaf);
   for(const y of [1.05,1.27])put('wardrobe handle foot',[x+.568,y,handleZ],[.012,.018,.008],'brass',leaf);
   const hingeZ=i===0?a:b;
   for(const y of [.42,1.22,2.13]){const pin=new THREE.Mesh(new THREE.CylinderGeometry(.004,.004,.05,12),material('chrome','second'));pin.name='wardrobe hinge pin';pin.position.set(x+.549,y,hingeZ);pin.castShadow=pin.receiveShadow=true;leaf.add(pin);parts++;}
   const bnd=bounds(leaf);leaves.push({min:bnd.min.toArray(),max:bnd.max.toArray(),pivot:[x+.549,hingeZ],angle:i===0?Math.PI/2:-Math.PI/2});
  }
  const b=bounds(parent);items.push({id:'second-wardrobe',room:'second',min:b.min.toArray(),max:b.max.toArray(),blocking:true,frontDirection:[1,0,0],backWall:'c-wall-12',cabinetDoors:leaves,storage:{width:w,depth:d,height:h,clearInternalDepth:.518},useZone:{min:[x+.965,0,z],max:[x+1.615,2.4,z+w]}});
 }
 function build(){if(built)return;built=true;
  if(apartment.id==='b'){
   add('living-sofa','living','sofa',[.085,4.65,.847,2.10],-Math.PI/2);add('coffee-table','living','coffee',[1.35,5.35,.60,.55]);add('tv-console','living','console',[3.068,5.20,.347,1.40],-Math.PI/2);tv('living',3.24,5.90,1.26,-Math.PI/2);
   // Keep the hall's full axis open. A two-seat breakfast booth against the
   // kitchen's south wall also leaves the cross-route to the bedrooms open;
   // loose chairs here would occupy that turn even with a clear east aisle.
   bench('dining',1.55,2.535,1.10,.42);add('dining-table','dining','dining-table',[1.55,3.02,1.10,.65],Math.PI/2,.75);
   add('fridge','dining','fridge',[2.708,2.535,.707,.62],Math.PI);
   add('kitchen-sink','kitchen','kitchen-north',[1.585,.085,1.16,.665]);add('kitchen-cook','kitchen','kitchen-east',[2.745,.75,.67,1.615],-Math.PI/2,null,.0015);faucet(2.165,.1525,0);hood(3.415,1.95,-Math.PI/2);
   add('study-desk','study','study-desk',[7.285,1.80,.73,1.38],-Math.PI/2);add('study-chair','study','chair',[6.62,2.20,.563,.436],-Math.PI/2);
   add('bath-shower','bath','shower',[3.585,1.585,.78,.819]);add('toilet','bath','toilet',[4.65,1.585,.394,.736]);add('bath-vanity','bath','vanity',[3.585,2.975,.8,.44],0,null,.31,false);
   add('master-bed','master','master-bed',[7.495,6.45,2.02,1.50],-Math.PI/2);add('master-wardrobe','master','master-wardrobe',[8.935,4.885,.58,1.40],-Math.PI/2);box('master-nightstand','master',[9.115,8.05,.40,.40],.0015,.48,'oak','furniture',true);
   add('second-bed','second','second-bed',[3.585,6.05,1.94,1.20],Math.PI/2);add('second-wardrobe','second','second-wardrobe',[3.585,4.885,1.50,.58]);box('second-nightstand','second',[3.585,7.35,.40,.40],.0015,.48,'oak','furniture',true);
   add('balcony-laundry','balcony','laundry-stack',[.085,7.78,.696,.68],-Math.PI/2);add('balcony-vanity','balcony','balcony-vanity',[.085,7.27,.567,.5],-Math.PI/2);
   box('corner-base','kitchen',[2.745,.085,.67,.665],.0015,.9,'oak');box('corner-top','kitchen',[2.745,.085,.67,.665],.9015,.038,'stone');
   shelves('storage',9.285,3.585,.23,1.13);shelves('storage',8.45,3.585,.835,.23);shelves('storage',8.60,4.485,.685,.23);
   curtains('second',4.95,7.67,1.75);curtains('master',8.0,8.37,2.0);
  }else{
   // The model's back is +Z: angle zero puts its back against the bedroom
   // wall and its seats towards the north-wall TV. Keep the east hall open.
   add('living-sofa','living','sofa',[3.285,4.768,1.65,.847],0);
   add('tv-console','living','console',[3.05,2.685,1.45,.32]);tv('living',3.775,2.735,1.20,0,.77);
   add('dining-table','dining','dining-table',[1.585,2.785,.55,1.05],Math.PI/2,.75);
   add('dining-chair-1','dining','chair',[2.185,2.82,.40,.40],Math.PI/2,.74);
   add('dining-chair-2','dining','chair',[2.185,3.40,.40,.40],Math.PI/2,.74);
   add('kitchen-sink','kitchen','kitchen-north',[2.685,.75,.665,1.12],Math.PI/2);add('kitchen-cook','kitchen','kitchen-east',[3.35,.085,1.165,.665]);faucet(2.7525,1.31,Math.PI/2);hood(3.93,.085,0);add('fridge','kitchen','fridge',[2.685,1.87,.707,.62],-Math.PI/2);
   add('bath-shower','bath','shower',[.085,2.685,1.33,.90]);
   add('toilet','bath','toilet',[.085,3.87,.736,.394],Math.PI/2);
   add('bath-vanity','bath','vanity',[.085,4.50,.44,.65],-Math.PI/2,null,.31,false);
   add('master-bed','master','master-bed',[.085,6.95,2.02,1.50],Math.PI/2);add('master-wardrobe','master','master-wardrobe',[.085,5.785,1.6,.58]);box('master-nightstand','master',[.085,8.54,.40,.35],.0015,.48,'oak','furniture',true);
   add('second-bed','second','second-bed',[3.285,6.565,1.94,1.20],Math.PI/2);
   compactSecondWardrobe();
   add('balcony-laundry','balcony','laundry-stack',[5.319,9.10,.696,.68],Math.PI/2);add('balcony-vanity','balcony','balcony-vanity',[5.448,8.59,.567,.5],Math.PI/2);
   box('corner-base','kitchen',[2.685,.085,.665,.665],.0015,.9,'oak');box('corner-top','kitchen',[2.685,.085,.665,.665],.9015,.038,'stone');
   curtains('master',1.6,8.97,1.95);curtains('second',4.65,8.17,1.9);
  }
  if(apartment.id==='b')hob(3.415,1.95,-Math.PI/2);else hob(3.93,.085,0);
  // Unit-size and mounting diagnostics are recorded before material merging.
  for(const item of items){const r=rooms.find(r=>r.id===item.room),gaps=[item.min[0]-r.x,r.x+r.w-item.max[0],item.min[2]-r.z,r.z+r.d-item.max[2]];mounting.push({id:item.id,room:item.room,roomBoundaryGaps:gaps});}
  for(const parent of Object.values(layers)){parent.updateMatrixWorld(true);const inv=parent.matrixWorld.clone().invert(),buckets=new Map(),meshes=[];parent.traverse(m=>{if(m.isMesh)meshes.push(m)});
   for(const m of meshes){if(!buckets.has(m.material))buckets.set(m.material,{position:[],normal:[],uv:[],color:[]});const b=buckets.get(m.material),g=m.geometry.index?m.geometry.toNonIndexed():m.geometry.clone();g.applyMatrix4(inv.clone().multiply(m.matrixWorld));for(const key of ['position','normal','uv'])for(const v of g.attributes[key].array)b[key].push(v);if(g.attributes.color){for(const v of g.attributes.color.array)b.color.push(v);}else for(let i=0;i<g.attributes.position.count*3;i++)b.color.push(1);g.dispose();}
   parent.clear();for(const [mat,b] of buckets){const g=new THREE.BufferGeometry();for(const key of ['position','normal','uv','color'])g.setAttribute(key,new THREE.Float32BufferAttribute(b[key],key==='uv'?2:3));mat.vertexColors=true;const m=new THREE.Mesh(g,mat);m.castShadow=!mat.transparent;m.receiveShadow=true;parent.add(m);}
  }
 }
 function presetPalette(value){return Object.fromEntries(rooms.map(r=>[r.id,value==='bare'?{wall:{color:'#b8b6ae',material:'concrete'},ceiling:{color:'#c5c2b9',material:'concrete'},floor:{color:'#a29f96',material:'concrete'}}:{wall:{color:r.id==='bath'?'#c4beb0':'#e7dfd2',material:r.id==='bath'?'tile':'paint'},ceiling:{color:'#f3eee4',material:'paint'},floor:{color:['kitchen','bath','balcony','storage','equipment1','equipment2'].includes(r.id)?'#c8c1b2':'#b08c67',material:['kitchen','bath','balcony','storage','equipment1','equipment2'].includes(r.id)?'tile':'parquet'}}]));}
 function update(next=mode){mode=next;group.visible=preset==='a'&&$('showFurniture').checked;for(const g of Object.values(layers))g.visible=g.userData.layer!=='wall'||mode==='walk';$('showFurniture').disabled=preset==='bare';if(preset==='bare')$('showFurniture').checked=false;$('decorPreset').value=preset;$('decorStatus').textContent=preset==='a'?apartment.label+' · 家装 A：暖木、米白、深蓝，家具按本户型独立布置。'+(apartment.id==='c'?'次卧采用西北角窄衣柜，柜宽0.76m；床南侧约0.55m，适合单人通行。':''):'毛坯 · 无家具，水泥基底。';renderer.shadowMap.needsUpdate=true;}
 function apply(value,restoring=false){value=value==='a'?'a':'bare';if(value!==preset&&!restoring){if(value==='a'){bareFinishes=finishes.diagnostics.rooms;finishes.restore(aFinishes||presetPalette(value));$('showFurniture').checked=true;}else{aFinishes=finishes.diagnostics.rooms;finishes.restore(bareFinishes||presetPalette(value));}}preset=value;if(value==='a')build();update();}
 finishes.restore(presetPalette('bare'));$('decorPreset').addEventListener('change',e=>apply(e.target.value));
 return {apply,update,read:()=>({preset,bareFinishes,aFinishes}),restore(data){apply(data?.preset||'bare');},clearAt(x,z){if(preset!=='a'||!$('showFurniture').checked)return true;const px=x+3.1,pz=z+6.25,r=.13;return !items.some(b=>b.blocking&&px>b.min[0]-r&&px<b.max[0]+r&&pz>b.min[2]-r&&pz<b.max[2]+r)},itemsForDoor:()=>items,get diagnostics(){return {preset,built,visible:group.visible,parts,items,mounting,furnitureCount:preset==='a'?items.length:0,architectureUnchanged:true,family:apartment.id};}};
}

function createApartmentBuildingGhost(options){
 const data=window.HOUSE_APARTMENT,group=new THREE.Group();options.scene.add(group);let floor=18,height=3,total=24;
 const material=new THREE.LineBasicMaterial({color:'#487b83',transparent:true,opacity:.28,depthWrite:false});
 function rebuild(f,h,t){floor=f;height=h;total=t;group.traverse(m=>{if(m.geometry)m.geometry.dispose();});group.clear();const p=[];for(let level=0;level<=total;level++)for(let i=0;i<data.slab.length;i++){const a=data.slab[i],b=data.slab[(i+1)%data.slab.length],y=(level-floor+1)*height;p.push(a[0]-3.1,y,a[1]-6.25,b[0]-3.1,y,b[1]-6.25);}for(const a of data.slab)p.push(a[0]-3.1,-(floor-1)*height,a[1]-6.25,a[0]-3.1,(total-floor+1)*height,a[1]-6.25);const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));group.add(new THREE.LineSegments(g,material));}
 return {rebuild,update(mode){group.visible=mode==='orbit'&&document.getElementById('showBuilding').checked},get bounds(){return new THREE.Box3(new THREE.Vector3(-data.width/2,-(floor-1)*height,-data.depth/2),new THREE.Vector3(data.width/2,(total-floor+1)*height,data.depth/2))},get diagnostics(){return {visible:group.visible,floor,storeyHeight:height,totalFloors:total,bottom:-(floor-1)*height,top:(total-floor+1)*height,reference:'本户型叠层示意，楼内位置未经门牌核对'}}};
}

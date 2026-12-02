/* Metric host facade for B/C. Every repeated opening comes from the same plan
   as the live apartment; world registration is separate from its baked root. */
function createHouseApartmentEnvelope({profile,parent,floors,storey,floor,boxes,planes,addGeometry,materials}){
 const {wall,frame,glass,slab,door}=materials,upper=new THREE.Group(),current=new THREE.Group();parent.add(upper,current);
 const stages=[{group:parent,rows:[],flats:[]},{group:current,rows:[],flats:[]},{group:upper,rows:[],flats:[]}],openings=[],unitBounds=[],sectionBatches=[];
 const at=(unit,p)=>{const kit=profile.kits[unit.family];return [unit.origin[0]+(unit.mirror?kit.width-p[0]:p[0])-profile.centre[0],unit.origin[1]+p[1]-profile.centre[1]];};
 function part(stage,unit,source,a,b,low,high,thickness,offset,mat){if(b-a<.001||high-low<.001)return;const along=source.a[1]===source.b[1],start=along?Math.min(source.a[0],source.b[0]):Math.min(source.a[1],source.b[1]),point=along?[start+(a+b)/2,source.a[1]+offset]:[source.a[0]+offset,start+(a+b)/2],p=at(unit,point);stage.rows.push({mat,along,v:[p[0],(low+high)/2,p[1],along?b-a:thickness,high-low,along?thickness:b-a]});}
 function slabFace(stage,polygon,y){const shape=new THREE.Shape(polygon.map(([x,z])=>new THREE.Vector2(x,z))),g=new THREE.ShapeGeometry(shape);g.rotateX(Math.PI/2);g.translate(0,y,0);const p=g.attributes.position,index=g.index;for(let i=0;i<(index?.count||p.count);i++){const n=index?index.getX(i):i;stage.flats.push(p.getX(n),p.getY(n),p.getZ(n));}g.dispose();}
 function slabEdges(stage,base,omitActive=false){for(const edge of profile.slabEdges){if(omitActive&&edge.owner===profile.activeUnit)continue;const a=edge.a,b=edge.b,along=a[1]===b[1];stage.rows.push({mat:slab,v:[(a[0]+b[0])/2-profile.centre[0],base+.0015-.08,(a[1]+b[1])/2-profile.centre[1],along?Math.abs(b[0]-a[0]):.10,.16,along?.10:Math.abs(b[1]-a[1])]});}}
 for(let level=1;level<=floors;level++){
  const stage=level<floor?stages[0]:level===floor?stages[1]:stages[2],base=(level-1)*storey;
  for(const unit of profile.units){const kit=profile.kits[unit.family],selected=unit.id===profile.activeUnit;
   if(level===floor&&selected)continue; // The real apartment owns its full floor.
   const polygon=kit.slab.map(p=>at(unit,p));slabFace(stage,polygon,base+.0015);
   for(const source of kit.walls){const along=source.a[1]===source.b[1],length=Math.abs(source.b[along?0:1]-source.a[along?0:1]),height=Math.min(source.height||2.96,storey-.04),t=source.t,ops=(source.openings||[]).slice().sort((a,b)=>a.a-b.a);let previous=0;
    // Clip only the shared part. The A side above B/C's recessed north end
    // remains external and must not disappear with the shared side below it.
    const spans=unit.sideExposures[source.id]||[[0,length]];if(!spans.length)continue;
    const panel=(a,b,lo,hi,mat=wall,thickness=t,offset=0)=>{for(const [from,to] of spans)part(stage,unit,source,Math.max(a,from),Math.min(b,to),base+lo,base+hi,thickness,offset,mat);};
    if(source.guard){panel(0,length,.04,.88,glass,.025);panel(0,length,.90,.95,frame,.06);panel(0,length,.02,.055,frame,.06);for(const pos of [0,length])panel(Math.max(0,pos-.022),Math.min(length,pos+.022),.02,.95,frame,.045);continue;}
    for(const op of ops){panel(previous,op.a,0,height);const window=op.kind==='window',sliding=op.kind==='sliding',bottom=window?(op.bottom??.9):sliding?.05:0,top=op.top??(window?2.3:2.1),offset=op.exteriorSide?(op.exteriorSide*(t-(op.frameDepth||.065))/2):0;
     panel(op.a,op.b,0,Math.max(0,bottom));panel(op.a,op.b,top,height);
     if(window||sliding){panel(op.a,op.b,bottom,top,glass,.025,offset);for(const ratio of op.mullions||[0,.5,1]){const pos=op.id&&ratio===0?op.a+.0175:op.id&&ratio===1?op.b-.0175:op.a+(op.b-op.a)*ratio;panel(pos-.0175,pos+.0175,bottom,top,frame,.065,offset);}for(let rail of [{height:bottom,from:0,to:1},...(op.transoms||[]),{height:top,from:0,to:1}]){if(typeof rail==='number')rail={height:rail,from:0,to:1};panel(op.a+(op.b-op.a)*rail.from,op.a+(op.b-op.a)*rail.to,op.id?Math.max(bottom,rail.height-.025):rail.height-.025,op.id?Math.min(top,rail.height+.025):rail.height+.025,frame,.065,offset);}
     }else panel(op.a,op.b,0,top,door,.045);
     if(selected&&Math.abs(level-floor)<=1){const start=Math.min(source.a[along?0:1],source.b[along?0:1]),center=along?[start+(op.a+op.b)/2,source.a[1]+offset]:[source.a[0]+offset,start+(op.a+op.b)/2],p=at(unit,center);openings.push({floor:level,id:op.sourceId||op.id||op.door,wallId:source.id,kind:op.kind,center:[p[0],base+(bottom+top)/2,p[1]],bottom:base+bottom,top:base+top,width:op.b-op.a});}
     previous=op.b;
    }panel(previous,length,0,height);
   }
  }
  // Keep the shared core separate and schematic. Its walls do not supply
  // window columns for the selected apartment.
  for(const polygon of profile.common){const p=polygon.map(([x,z])=>[x-profile.centre[0],z-profile.centre[1]]);slabFace(stage,p,base+.0015);}
  slabEdges(stage,base,level===floor);
  for(const source of profile.commonWalls){const a=source.a,b=source.b,along=a[1]===b[1];stage.rows.push({mat:wall,v:[(a[0]+b[0])/2-profile.centre[0],base+(storey-.04)/2,(a[1]+b[1])/2-profile.centre[1],along?b[0]-a[0]:source.t,storey-.04,along?source.t:b[1]-a[1]]});}
 }
 slabEdges(stages[2],floors*storey);
 for(const stage of stages){for(const mat of [wall,frame,glass,slab,door]){const planar=mat===frame||mat===glass||mat===door,rows=stage.rows.filter(r=>r.mat===mat).map(r=>planar?[r.v[0],r.v[1],r.v[2],r.along?r.v[3]:r.v[5],r.v[4],1,r.along?0:Math.PI/2]:r.v),mesh=(planar?planes:boxes)(rows,mat,stage.group);if(mesh){mesh.userData.hostEnvelope=true;if(stage===stages[1])sectionBatches.push({mesh,rows,original:mesh.isInstancedMesh?null:mesh.geometry.attributes.position.array.slice(),vertices:planar?4:24});}}
  if(stage.flats.length){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(stage.flats,3));g.computeVertexNormals();const mesh=addGeometry(stage.group,g,slab);mesh.userData.hostEnvelope=true;}
 }
 // Roof caps repeat the registered footprint, rather than the old 31.5m box.
 stages[2].flats=[];for(const unit of profile.units)slabFace(stages[2],profile.kits[unit.family].slab.map(p=>at(unit,p)),floors*storey+.0015);for(const polygon of profile.common)slabFace(stages[2],polygon.map(([x,z])=>[x-profile.centre[0],z-profile.centre[1]]),floors*storey+.0015);
 if(stages[2].flats.length){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(stages[2].flats,3));g.computeVertexNormals();addGeometry(upper,g,slab);}
 for(const unit of profile.units){const kit=profile.kits[unit.family],p=kit.slab.map(p=>at(unit,p));unitBounds.push({id:unit.id,family:unit.family,min:[Math.min(...p.map(p=>p[0])),Math.min(...p.map(p=>p[1]))],max:[Math.max(...p.map(p=>p[0])),Math.max(...p.map(p=>p[1]))]});}
 let sectionHeight=Infinity;const dummy=new THREE.Object3D(),cutBase=(floor-1)*storey;
 function section(height){if(height===sectionHeight)return;sectionHeight=height;const cap=cutBase+height;for(const {mesh,rows,original,vertices} of sectionBatches){if(mesh.isInstancedMesh){rows.forEach((v,i)=>{const lo=v[1]-v[4]/2,hi=Math.min(v[1]+v[4]/2,cap),visible=hi>lo;dummy.position.set(v[0],(lo+hi)/2,v[2]);dummy.rotation.set(0,v[6]||0,0);dummy.scale.set(visible?v[3]:0,visible?hi-lo:0,visible?v[5]:0);dummy.updateMatrix();mesh.setMatrixAt(i,dummy.matrix);});mesh.instanceMatrix.needsUpdate=true;}else{const p=mesh.geometry.attributes.position;for(let i=0;i<p.count;i++){const row=rows[Math.floor(i/vertices)],visible=row[1]-row[4]/2<cap;p.setXYZ(i,visible?original[i*3]:row[0],visible?Math.min(original[i*3+1],cap):cap,visible?original[i*3+2]:row[2]);}p.needsUpdate=true;mesh.geometry.computeBoundingSphere();}}}
 return {upper,current,section,total:floors*storey,diagnostics:{family:profile.family,width:profile.width,activeCentre:profile.activeCentre,registration:'south-aligned metric unit; mirrored as one registered building',selectedFloorOmitted:true,unitBounds,openings,sourceHashes:profile.sourceHashes,placementConfirmed:false}};
}

function createRegisteredBuildingGhost(options){
 const profile=window.HOUSE_SITE_ENVIRONMENT.hostEnvelope,group=new THREE.Group();options.scene.add(group);
 const material=new THREE.LineBasicMaterial({color:'#487b83',transparent:true,opacity:.28,depthWrite:false}),activeMaterial=new THREE.LineBasicMaterial({color:'#d49c35',transparent:true,opacity:.9,depthWrite:false});let floor=18,height=3,total=24;
 const points=profile.footprint.map(([x,z])=>[x-profile.activeCentre[0],z-profile.activeCentre[1]]);
 const active=profile.units.find(u=>u.id===profile.activeUnit),kit=profile.kits[active.family],unit=kit.slab.map(([x,z])=>[active.origin[0]+x-profile.activeCentre[0],active.origin[1]+z-profile.activeCentre[1]]);
 function rebuild(f,h,n){floor=f;height=h;total=n;group.traverse(m=>m.geometry?.dispose());group.clear();const p=[],highlight=[],bottom=-(f-1)*h,top=n*h+bottom;
  for(let level=0;level<=n;level++){const y=bottom+level*h;for(let i=0;i<points.length;i++){const a=points[i],b=points[(i+1)%points.length];p.push(a[0],y,a[1],b[0],y,b[1]);}}
  for(const a of points)p.push(a[0],bottom,a[1],a[0],top,a[1]);
  for(let i=0;i<unit.length;i++){const a=unit[i],b=unit[(i+1)%unit.length];highlight.push(a[0],-.20,a[1],b[0],-.20,b[1]);}
  for(const [list,mat] of [[p,material],[highlight,activeMaterial]]){const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(list,3));group.add(new THREE.LineSegments(g,mat));}
 }
 return {rebuild,update(mode){group.visible=mode==='orbit'&&document.getElementById('showBuilding').checked;},get bounds(){return new THREE.Box3(new THREE.Vector3(Math.min(...points.map(p=>p[0]))-.2,-(floor-1)*height,Math.min(...points.map(p=>p[1]))-.2),new THREE.Vector3(Math.max(...points.map(p=>p[0]))+.2,(total-floor+1)*height,Math.max(...points.map(p=>p[1]))+.2));},get diagnostics(){return {visible:group.visible,floor,storeyHeight:height,totalFloors:total,footprint:profile.footprint,activeCentre:profile.activeCentre,apartmentLocation:profile.activeUnit,reference:profile.basis,bottom:-(floor-1)*height,top:(total-floor+1)*height};}};
}

/* Read live and repeated glass vertices in world space. */
async function geometry(p){return p.evaluate(()=>{
 const {scene,root,renderer,architecturalMeshes}=__envelopeTest,T=THREE,env=houseViewer.environment,profile=HOUSE_SITE_ENVIRONMENT.hostEnvelope,floor=houseViewer.floor,sign=houseViewer.apartmentSide.mirrorX;
 root.updateMatrixWorld(true);scene.updateMatrixWorld(true);
 const meshes=[];scene.traverse(m=>{if(m.userData.hostEnvelope&&m.material.transparent)meshes.push(m)});
 const repeated=[];for(const m of meshes){if(m.isInstancedMesh){const matrix=new T.Matrix4();m.geometry.computeBoundingBox();for(let i=0;i<m.count;i++){m.getMatrixAt(i,matrix);const full=new T.Matrix4().multiplyMatrices(m.matrixWorld,matrix),box=m.geometry.boundingBox.clone().applyMatrix4(full);repeated.push({center:box.getCenter(new T.Vector3()).toArray(),span:box.getSize(new T.Vector3()).toArray()});}}else{const pos=m.geometry.attributes.position;for(let i=0;i<pos.count;i+=4){const box=new T.Box3();for(let j=0;j<4;j++)box.expandByPoint(new T.Vector3().fromBufferAttribute(pos,i+j).applyMatrix4(m.matrixWorld));repeated.push({center:box.getCenter(new T.Vector3()).toArray(),span:box.getSize(new T.Vector3()).toArray()});}}}
 const comparisons=[];
 for(const wall of HOUSE_PLAN_LAYOUT.walls)for(const op of wall.openings||[]){if(!['window','sliding'].includes(op.kind))continue;
  const along=wall.a[1]===wall.b[1],start=Math.min(wall.a[along?0:1],wall.b[along?0:1]),bottom=op.kind==='sliding'?.05:op.bottom??.9,top=op.top??(op.kind==='sliding'?2.1:2.3),offset=op.exteriorSide?op.exteriorSide*(wall.t-op.frameDepth)/2:0;
  const canonical=new T.Vector3(along?start+(op.a+op.b)/2:wall.a[0]+offset,(bottom+top)/2,along?wall.a[1]+offset:start+(op.a+op.b)/2),expected=canonical.clone().applyMatrix4(root.matrixWorld);
  const candidates=architecturalMeshes.filter(m=>m.userData.wallId===wall.id&&m.material.transparent).map(m=>({m,p:new T.Vector3().setFromMatrixPosition(m.matrixWorld)}));
  const live=candidates.sort((a,b)=>a.p.distanceTo(expected)-b.p.distanceTo(expected))[0];if(!live||live.p.distanceTo(expected)>.00001)throw Error('Live glass missing '+(op.sourceId||op.id));
  for(const delta of [-1,1]){if(floor+delta<1||floor+delta>24)continue;const target=live.p.clone().add(new T.Vector3(0,delta*3,0)),match=repeated.map(v=>({...v,d:new T.Vector3().fromArray(v.center).distanceTo(target)})).sort((a,b)=>a.d-b.d)[0];
   if(!match||match.d>.00002)throw Error('Repeated glass misregistered '+(op.sourceId||op.id)+' '+JSON.stringify({target:target.toArray(),match}));
   const width=Math.max(match.span[0],match.span[2]);if(Math.abs(width-(op.b-op.a))>.00002||Math.abs(match.span[1]-(top-bottom))>.00002)throw Error('Window span changed '+op.sourceId);
   comparisons.push({id:op.sourceId||op.id,delta,errorMetres:match.d,width,height:match.span[1]});
  }
 }
 let triangles=0,drawObjects=0;scene.getObjectByName('phmt-site-context').traverse(m=>{if(m.isMesh){drawObjects++;triangles+=(m.geometry.index?.count||m.geometry.attributes.position.count)/3*(m.isInstancedMesh?m.count:1);}});
 return {floor,sign,comparisons,triangles,drawObjects,memory:{...renderer.info.memory},anchor:env.anchor,mirror:houseViewer.apartmentSide,hostUpperVisible:env.hostUpperVisible};
 });}

module.exports=geometry;

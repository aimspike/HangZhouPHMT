/* Offline Cycles irradiance/AO and reflection bases. WebGL1 only decodes data.
   Bake validity is checked against layout, door configuration and surface colors;
   Changed settings reuse sky/lamp transport as an approximate indirect basis,
   with live solar blockers and scene reflections, rather than a fixed match. */
function createHouseStaticLighting(options){
 'use strict';
 const {root,renderer}=options,original=window.HOUSE_STATIC_LIGHTING,$=id=>document.getElementById(id);
 const mobileAtlas=!!original?.mobileAtlasSize&&(options.mobile||renderer.capabilities.maxTextureSize<original.atlasSize*2);
 const selectLayouts=layouts=>Object.fromEntries(Object.entries(layouts).map(([key,value])=>[key,{...value,atlas:value.mobileAtlas||value.atlas,reflections:value.mobileReflections||value.reflections}]));
 // Small devices download their own chart-aware reduction. Keep geometry and
 // the sampling/transport quality shared; do not decode an unused large atlas.
 const data=mobileAtlas?{...original,atlasSize:original.mobileAtlasSize,charts:original.mobileCharts,rects:original.mobileRects,layouts:selectLayouts(original.layouts),east:{...original.east,layouts:selectLayouts(original.east.layouts)}}:original;
 const decodeBudget=(options.mobile||mobileAtlas?48:original?.qualityBake?160:48)*1024*1024;
 const enabled={value:0},compatible={value:0},atlas={value:null},attached=new WeakSet(),furniture=[],images=new Map(),envCache=new Map();
 const stats={enabled:false,ready:false,layout:null,time:null,side:'west',reason:'initializing',atlasSize:data?.atlasSize||0,states:data?.states.length||0,architectureMeshes:0,furnitureMeshes:0,matchedVertices:0,decodedImages:0,decodeCacheBytes:0,updates:0,reflectionBakes:0,error:null,composeMs:0};
 let texture=null,stamp='',request=0,dirty=true,active=null,reflectionRevision=0;
 function decode(spec){if(images.has(spec.file))return images.get(spec.file);const task=(async()=>{const image=new Image();image.src=spec.image;try{await image.decode();}catch(error){images.delete(spec.file);window.houseBoot?.resourceError?.('光照资源下载未完成，请检查网络后重新加载。');throw error;}const c=document.createElement('canvas');c.width=spec.width;c.height=spec.height;const ctx=c.getContext('2d',{willReadFrequently:true});ctx.drawImage(image,0,0);const bytes=ctx.getImageData(0,0,c.width,c.height).data,packed=spec.precision===16,width=packed?c.width/2:c.width,values=new Float32Array(width*c.height*3);for(let y=0;y<c.height;y++)for(let x=0;x<width;x++){const from=(y*c.width+x*(packed?2:1))*4,to=((c.height-1-y)*width+x)*3;for(let k=0;k<3;k++){const v=packed?(bytes[from+k]*256+bytes[from+4+k])/65535:bytes[from+k]/255;values[to+k]=spec.range===1?v:v*v*spec.range;}}stats.decodedImages++;stats.decodeCacheBytes+=values.byteLength;task.byteLength=values.byteLength;for(const [key,old] of images){if(stats.decodeCacheBytes<=decodeBudget)break;if(old.byteLength&&key!==spec.file){images.delete(key);stats.decodeCacheBytes-=old.byteLength;}}return values;})();images.set(spec.file,task);return task;}
 function bytes(s){const t=atob(s),b=new Uint8Array(t.length);for(let i=0;i<t.length;i++)b[i]=t.charCodeAt(i);return b;}
 function geometryKey(m){const matrix=root.matrixWorld.clone().invert().multiply(m.matrixWorld),normalMatrix=new THREE.Matrix3().getNormalMatrix(matrix),p=m.geometry.attributes.position,n=m.geometry.attributes.normal,v=new THREE.Vector3();let hash=2166136261;for(const [a,normal] of [[p,false],[n,true]])for(let i=0;i<a.count;i++){v.fromBufferAttribute(a,i);if(normal)v.applyMatrix3(normalMatrix).normalize();else v.applyMatrix4(matrix);for(const x of [v.x,v.y,v.z])hash=Math.imul(hash^Math.round(x*100000),16777619)>>>0;}return p.count+'-'+hash.toString(16).padStart(8,'0');}
 function wrap(m,kind){
  if(m.userData.houseStaticKind===kind)return m;const clone=m;clone.userData.houseStaticKind=kind;const base=clone.onBeforeCompile,key=clone.customProgramCacheKey;
  clone.onBeforeCompile=shader=>{base.call(clone,shader);shader.uniforms.houseStaticEnabled=enabled;shader.uniforms.houseCompatibleEnabled=compatible;
   shader.fragmentShader='uniform float houseStaticEnabled,houseCompatibleEnabled;\n'+shader.fragmentShader;
   if(kind==='architecture'){
    shader.uniforms.houseStaticAtlas=atlas;shader.vertexShader='attribute vec2 houseStaticUV;varying highp vec2 houseStaticVUV;\n'+shader.vertexShader;shader.vertexShader=shader.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nhouseStaticVUV=houseStaticUV;');shader.fragmentShader='varying highp vec2 houseStaticVUV;uniform highp sampler2D houseStaticAtlas;\n'+shader.fragmentShader;
    shader.fragmentShader=shader.fragmentShader.replace('#include <lights_fragment_end>',`if(houseStaticEnabled>0.5||houseCompatibleEnabled>0.5){vec4 bakedStatic=texture2D(houseStaticAtlas,vec2(houseStaticVUV.x,houseStaticVUV.y*.5));vec3 lowStatic=texture2D(houseStaticAtlas,vec2(houseStaticVUV.x,houseStaticVUV.y*.5+.5)).rgb;vec3 encodedStatic=bakedStatic.rgb*.9961089494+lowStatic*.0038910506;vec3 staticLight=encodedStatic*encodedStatic*8.0;
     irradiance=PI*(staticLight+vec3(.004)*bakedStatic.a);
     if(houseCompatibleEnabled>0.5){vec3 solar=texture2D(houseSunMap,vUv2).rgb;vec3 bounce=texture2D(houseSunBounceMap,vUv2).rgb;irradiance+=PI*houseSunGain*houseSunColor*(dot(solar,houseSunWeights)*houseDoorVisibility()+1.5*dot(bounce*bounce,houseSunWeights));}}
     #include <lights_fragment_end>`);
    shader.fragmentShader=shader.fragmentShader.replace('#include <aomap_fragment>','#include <aomap_fragment>\nif(houseStaticEnabled>0.5)reflectedLight.indirectSpecular*=mix(1.0,texture2D(houseStaticAtlas,vec2(houseStaticVUV.x,houseStaticVUV.y*.5)).a,.45);');
   }else{
    shader.vertexShader='attribute vec3 houseStaticLight;varying highp vec3 houseStaticVertexLight;\n'+shader.vertexShader;shader.vertexShader=shader.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nhouseStaticVertexLight=houseStaticLight;');shader.fragmentShader='varying highp vec3 houseStaticVertexLight;\n'+shader.fragmentShader;
    shader.fragmentShader=shader.fragmentShader.replace('#include <color_fragment>','#include <color_fragment>\n#ifdef USE_COLOR\nif(houseStaticEnabled>0.5)diffuseColor.rgb/=max(vColor,vec3(.2));\n#endif');
    shader.fragmentShader=shader.fragmentShader.replace('#include <lights_fragment_end>','if(houseStaticEnabled>0.5||houseCompatibleEnabled>0.5)irradiance=PI*houseStaticVertexLight;\n#include <lights_fragment_end>\nif(houseStaticEnabled>0.5){reflectedLight.directDiffuse=vec3(0.0);reflectedLight.directSpecular=vec3(0.0);}');
   }
  };clone.customProgramCacheKey=()=>key.call(clone)+'-cycles-static-v2-rgb16-'+kind;clone.needsUpdate=true;return clone;
 }
 function atlasUV(id,u,v){const charts=data.charts?.[id];if(!charts){const r=data.rects[id];return [(r[0]+u*r[2])/data.atlasSize,(r[1]+v*r[3])/data.atlasSize];}const map=window.HOUSE_BAKED_LIGHTING.maps.find(m=>m.id===id),px=u*map.width,py=v*map.height;let best=charts[0],distance=Infinity;for(const c of charts){const [x,y,w,h]=c.source,dx=Math.max(x+.5-px,0,px-(x+w-.5)),dy=Math.max(y+.5-py,0,py-(y+h-.5)),d=dx*dx+dy*dy;if(d<distance){distance=d;best=c;}}const [x,y,w,h]=best.source,[rx,ry,rw,rh]=best.rect,a=Math.max(0,Math.min(1,(px-x-.5)/Math.max(1,w-1))),b=Math.max(0,Math.min(1,(py-y-.5)/Math.max(1,h-1)));return [(rx+.5+a*(rw-1))/data.atlasSize,(ry+.5+b*(rh-1))/data.atlasSize];}
 function attach(){root.updateMatrixWorld(true);const decor=root.children.find(g=>g.name==='家装预设 A');root.traverse(m=>{if(!m.isMesh||attached.has(m))return;let isDecor=false;for(let a=m.parent;a;a=a.parent)if(a===decor)isDecor=true;
   const rect=data.rects[m.userData.bakeId],g=m.geometry,materials=Array.isArray(m.material)?m.material:[m.material];
   if(rect&&g.attributes.uv2){const old=g.attributes.uv2,uv=new Float32Array(old.count*2);for(let i=0;i<old.count;i++){const a=atlasUV(m.userData.bakeId,old.getX(i),old.getY(i));uv[i*2]=a[0];uv[i*2+1]=a[1];}g.setAttribute('houseStaticUV',new THREE.BufferAttribute(uv,2));m.material=Array.isArray(m.material)?materials.map(mat=>wrap(mat,'architecture')):wrap(m.material,'architecture');stats.architectureMeshes++;attached.add(m);
   }else if(isDecor&&g.attributes.normal&&materials.every(m=>m.isMeshStandardMaterial&&!m.transparent)){
    const key=geometryKey(m),record=(options.mobile?original.layouts.a.mobileMeshes:original.layouts.a.meshes)[key];if(!record)return;const indices=new Uint32Array(bytes(record.indices).buffer);if(indices.length!==g.attributes.position.count){stats.error='Furniture bake vertex count mismatch';return;}const values=new Float32Array(indices.length*3);g.setAttribute('houseStaticLight',new THREE.BufferAttribute(values,3));m.material=wrap(m.material,'furniture');furniture.push({mesh:m,indices,values});stats.furnitureMeshes++;stats.matchedVertices+=indices.length;attached.add(m);
   }
  });}
 function eastLayout(layout){const base=data.layouts[layout],east=data.east.layouts[layout];return {...base,atlas:{...base.atlas,...east.atlas},vertices:{...base.vertices,...east.vertices},mobileVertices:{...base.mobileVertices,...east.mobileVertices},reflections:Object.fromEntries(Object.entries(base.reflections).map(([id,v])=>[id,{...v,...east.reflections[id]}]))};}
 function weights(s){return {sky:s.sky,solar:s.sun,sunColor:s.sunColor,lamp:s.lamp};}
 async function sources(set,time,w){const [sky,sun,lamps,ao]=await Promise.all([w.sky?decode(set.sky):null,time==='night'||!w.solar?null:decode(set[time]),w.lamp?decode(set.lamps):null,set.ao?decode(set.ao):null]);return {sky,sun,lamps,ao};}
 function combine(source,w){const values=new Float32Array((source.sky||source.sun||source.lamps||source.ao).length);for(let i=0;i<values.length;i++)values[i]=(source.sky?source.sky[i]*w.sky:0)+(source.sun?source.sun[i]*w.solar*w.sunColor[i%3]:0)+(source.lamps?source.lamps[i]*w.lamp:0);return values;}
 async function compose(s,token,reason=null){const start=performance.now(),entry=s.side==='east'?eastLayout(s.layout):data.layouts[s.layout],w=weights(s);if(reason)w.solar=0;const a=await sources(entry.atlas,s.time,w),v=s.layout==='a'?await sources(options.mobile?entry.mobileVertices:entry.vertices,s.time,w):null;
  if(token!==request)return;const combined=combine(a,w),count=data.atlasSize*data.atlasSize,pixels=new Uint8Array(count*8);for(let i=0;i<count;i++){for(let k=0;k<3;k++){const q=Math.round(Math.sqrt(Math.min(1,Math.max(0,combined[i*3+k])/8))*65535);pixels[i*4+k]=q>>>8;pixels[(i+count)*4+k]=q&255;}pixels[i*4+3]=pixels[(i+count)*4+3]=Math.round(a.ao[i*3]*255);}
  // Both byte planes filter independently; interpolation commutes with the
  // hi*256+lo reconstruction. Requires no float-texture extension in WebGL1.
  if(!texture){texture=new THREE.DataTexture(pixels,data.atlasSize,data.atlasSize*2,THREE.RGBAFormat,THREE.UnsignedByteType);texture.minFilter=texture.magFilter=THREE.LinearFilter;texture.encoding=THREE.LinearEncoding;texture.generateMipmaps=false;atlas.value=texture;}else texture.image.data=pixels;texture.needsUpdate=true;
  if(v){const values=combine(v,w);for(const part of furniture){for(let i=0;i<part.indices.length;i++){const sample=part.indices[i]*3,ao=.65+.35*v.ao[sample];for(let k=0;k<3;k++)part.values[i*3+k]=(values[sample+k]+.004)*ao;}part.mesh.geometry.attributes.houseStaticLight.needsUpdate=true;}}
  if(reason)window.houseFallbackLighting?.apply(s);
  active={...s,w,revision:++reflectionRevision};stats.ready=true;stats.layout=s.layout;stats.time=s.time;stats.side=s.side;stats.updates++;stats.composeMs=performance.now()-start;stats.reason=reason||'matched fixed state';enabled.value=reason?0:1;compatible.value=reason?1:0;stats.enabled=!reason;stats.compatible=!!reason;stats.transport=reason?'Cycles sky/lamp basis + live solar blockers and scene reflections':'authored fixed state';
  for(const {texture} of envCache.values())texture?.dispose();envCache.clear();options.invalidateReflections?.();
 }
 // Furniture visibility is a viewing aid. Keep the selected finish / lighting
 // preset when hiding it; only the decor preset switches to the bare bake.
 function current(mode){const s=options.state(),layout=s.layout==='a'?'a':'bare';return {...s,layout,mode,lights:$('showLights').checked,ceiling:$('showCeiling').checked};}
 function valid(s){if(s.mode==='plan')return 'plan view';if(s.mode==='walk'&&!s.ceiling)return 'ceiling hidden';if(JSON.stringify(s.doors)!==JSON.stringify(data.doorReference))return 'door configuration changed';if(JSON.stringify(s.finishes)!==JSON.stringify(data.layouts[s.layout].finishes))return 'surface finishes changed';return null;}
 function prepare(mode){
  if(!data)return;const quick=[mode,$('decorPreset').value,$('showLights').checked,$('showCeiling').checked,document.body.dataset.time,$('apartmentSide').value,$('lightPower').value,$('daylightGain').value,$('skyGain').value].join('|');
  if(!dirty&&stamp===quick)return;dirty=false;stamp=quick;const s=current(mode),reason=valid(s);
  if(reason==='plan view'){enabled.value=compatible.value=0;stats.enabled=stats.compatible=false;stats.reason=reason;request++;return;}
  if(reason&&window.houseFallbackLighting&&!window.houseFallbackLighting.ready(s)){
   stats.reason='loading fallback lighting';const token=++request;
   window.houseFallbackLighting.ensure(s).then(()=>{if(token===request)dirty=true;}).catch(error=>{if(token!==request)return;stats.error=error.message;window.houseBoot.resourceError(error.message);});return;
  }
  // Keep physically baked sky/lamp transport when doors, finishes or the view
  // ceiling change. Direct sun uses the current door segments; reflections use
  // the current scene. This is an approximation, never an authored-state match.
  attach();if(!stats.ready){enabled.value=compatible.value=0;stats.enabled=stats.compatible=false;}
  stats.reason='decoding fixed state';const token=++request;
  compose(s,token,reason).catch(e=>{if(token!==request)return;stats.error=e.message;stats.reason='legacy lighting fallback';enabled.value=compatible.value=0;stats.enabled=stats.compatible=false;});
 }
 async function reflection(room){if(!active||!stats.enabled)return null;const id=active.revision+'-'+room;const cached=envCache.get(id);if(cached)return cached.promise||cached.texture;const snapshot=active,entry=(snapshot.side==='east'?eastLayout(snapshot.layout):data.layouts[snapshot.layout]).reflections[room];if(!entry)return null;
  const promise=(async()=>{const src=await sources(entry,snapshot.time,snapshot.w),values=combine(src,snapshot.w);if(active?.revision!==snapshot.revision)return null;const pixels=new Uint8Array(values.length/3*4);for(let i=0;i<values.length/3;i++){const r=values[i*3],g=values[i*3+1],b=values[i*3+2],maximum=Math.max(r,g,b);if(maximum<1e-10)continue;const e=Math.ceil(Math.log2(maximum)),scale=255/Math.pow(2,e);pixels[i*4]=Math.min(255,Math.round(r*scale));pixels[i*4+1]=Math.min(255,Math.round(g*scale));pixels[i*4+2]=Math.min(255,Math.round(b*scale));pixels[i*4+3]=e+128;}const texture=new THREE.DataTexture(pixels,(entry.sky||entry[snapshot.time]||entry.lamps).width/((entry.sky||entry[snapshot.time]||entry.lamps).precision===16?2:1),(entry.sky||entry[snapshot.time]||entry.lamps).height,THREE.RGBAFormat,THREE.UnsignedByteType);texture.encoding=THREE.RGBEEncoding;texture.mapping=THREE.EquirectangularReflectionMapping;texture.minFilter=texture.magFilter=THREE.NearestFilter;texture.generateMipmaps=false;texture.needsUpdate=true;stats.reflectionTextureSize=[texture.image.width,texture.image.height];stats.reflectionBakes++;envCache.set(id,{texture});return texture;})();envCache.set(id,{promise});return promise;
 }
 for(const event of ['input','change'])document.addEventListener(event,e=>{if(e.target.matches('#showFurniture'))return;if(e.target.matches('#showLights')||e.target.closest('#sidebar'))dirty=true;});document.addEventListener('click',e=>{if(e.target.closest('button[data-time],[data-door],#openAllDoors,#closeAllDoors,#decorShortcut,#resetFinishes'))dirty=true;});renderer.domElement.addEventListener('webglcontextrestored',()=>{dirty=true;request++;});
 return {prepare,reflection, get revision(){return reflectionRevision},get active(){return stats.enabled},invalidate(){dirty=true;},get diagnostics(){return {...stats,irradianceBits:16,decodeCacheBudget:decodeBudget,qualityProfile:original?.qualityBake?.profile?.id||'cycles-v1',atlasProfile:mobileAtlas?'mobile':'desktop',reflectionBits:original?.qualityBake?.profile?.reflectionPrecision||8,atlasTextureSize:texture?[texture.image.width,texture.image.height]:null,engine:data?.engine||null,samples:data?.samples,bounces:data?.bounces,scope:'Fixed default doors and authored material palettes; diffuse transport + full-scene AO + room reflection bases',runtimePathTracing:false};}};
}

/* Measure the displayed WebGL scene, not the UI. Bounded EV adaptation keeps
   motion, lamp changes and asynchronous bake/probe swaps free of exposure jumps. */
function createHouseAutoExposure({renderer,source}){
 const width=32,height=18,pixels=new Uint8Array(width*height*4);
 const target=new THREE.WebGLRenderTarget(width,height,{minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,depthBuffer:false,stencilBuffer:false});
 target.texture.encoding=THREE.LinearEncoding;target.texture.generateMipmaps=false;
 const scene=new THREE.Scene(),camera=new THREE.OrthographicCamera(-1,1,1,-1,0,1);
 const material=new THREE.ShaderMaterial({uniforms:{source:{value:source.texture},meterRect:{value:new THREE.Vector4(0,0,1,1)}},depthTest:false,depthWrite:false,toneMapped:false,
  vertexShader:'varying vec2 uvMeter;void main(){uvMeter=uv;gl_Position=vec4(position.xy,0.0,1.0);}',
  fragmentShader:'varying vec2 uvMeter;uniform sampler2D source;uniform vec4 meterRect;void main(){gl_FragColor=vec4(texture2D(source,mix(meterRect.xy,meterRect.zw,uvMeter)).rgb,1.0);}'});
 scene.add(new THREE.Mesh(new THREE.PlaneGeometry(2,2),material));
 const stats={enabled:false,mode:'plan',status:'plan view',samples:0,meter:null,target:.53,exposure:renderer.toneMappingExposure,targetExposure:renderer.toneMappingExposure,settled:false,error:null,meterSize:[width,height],intervalMs:250,maxBrightenEVPerSecond:.42,maxDarkenEVPerSecond:.65};
 let active=false,lastFrame=0,lastSample=0,readySince=0,filtered=null,desired=renderer.toneMappingExposure,signature='',time='night',view='walk',timeTransition=null;
 // A deliberate time change can move the scene by several stops. Adapt sooner
 // and faster for this short transition; camera motion keeps the original pace.
 function beginTimeTransition(next){if(!active||next===time)return;timeTransition={from:time,to:next,readyAt:0};desired=renderer.toneMappingExposure;filtered=null;lastSample=0;readySince=0;stats.settled=false;}
 const clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),bounds=()=>view==='orbit'?(time==='night'?[.30,1.55]:time==='noon'?[.30,1.6]:[.30,2.4]):time==='night'?[.30,1.35]:time==='noon'?[.30,1.8]:[.30,2.7];
 function configure(enabled,baseline,preset,mode='walk'){
  if(enabled&&!active){renderer.toneMappingExposure=baseline;desired=baseline;filtered=null;readySince=0;lastSample=0;}
  if(!enabled){renderer.toneMappingExposure=baseline;desired=baseline;timeTransition=null;}
  active=enabled;time=preset;view=mode;stats.mode=mode;stats.target=mode==='orbit'?.46:.53;stats.enabled=enabled;stats.exposure=renderer.toneMappingExposure;stats.targetExposure=desired;
  if(!enabled){stats.status='plan view';stats.settled=false;}
 }
 function update(now,ready,state,region=null){
  // captureImage can render again in the same frame; wall-clock time prevents
  // screenshots and slow background tabs from accelerating eye adaptation.
  const dt=lastFrame?clamp((now-lastFrame)/1000,0,.05):0;lastFrame=now;
  if(!active)return;
  if(state!==signature){signature=state;readySince=0;filtered=null;stats.settled=false;}
  if(!ready){readySince=0;stats.status='waiting for lighting';stats.settled=false;return;}
  if(!readySince)readySince=now;
  const changing=!!timeTransition;
  if(changing&&!timeTransition.readyAt)timeTransition.readyAt=now;
  if(now-readySince<(changing?60:450)){stats.status='waiting for stable lighting';return;}
  if(now-lastSample>=(changing?100:stats.intervalMs)){
   const saved=renderer.getRenderTarget();
   try{
    material.uniforms.meterRect.value.fromArray(region||[0,0,1,1]);stats.meterRect=region?region.slice():[0,0,1,1];
    renderer.setRenderTarget(target);renderer.render(scene,camera);renderer.readRenderTargetPixels(target,0,0,width,height,pixels);
    const histogram=new Float32Array(256);let total=0;
    for(let y=1;y<height-1;y++)for(let x=1;x<width-1;x++){
     const i=(y*width+x)*4,luma=(.2126*pixels[i]+.7152*pixels[i+1]+.0722*pixels[i+2])/255;
     const nx=(x+.5)/width-.5,ny=(y+.5)/height-.5,weight=.35+Math.exp(-8*(nx*nx+ny*ny));
     histogram[Math.min(255,Math.floor(luma*255))]+=weight;total+=weight;
    }
    // Trim dark silhouettes and bright windows/luminaires. The remaining
    // central midtones guide exposure without letting the sky darken a room.
    let cumulative=0,sum=0,weight=0;
    for(let i=0;i<256;i++){const next=cumulative+histogram[i],w=Math.max(0,Math.min(next,total*.80)-Math.max(cumulative,total*.18));sum+=w*i/255;weight+=w;cumulative=next;}
    const measured=sum/Math.max(weight,1e-6),alpha=1-Math.exp(-Math.min(1,(now-lastSample)/1000)/(changing?.20:.65));
    filtered=filtered===null?measured:filtered+(measured-filtered)*alpha;
    const error=Math.log2(stats.target/Math.max(.035,filtered))*1.65;
    const [min,max]=bounds();desired=clamp(renderer.toneMappingExposure*Math.pow(2,Math.abs(error)<.045?0:error),min,max);
    stats.meter=measured;stats.filteredMeter=filtered;stats.samples++;stats.error=null;lastSample=now;
   }catch(error){stats.error=error.message;stats.status='meter fallback';desired=renderer.toneMappingExposure;}
   finally{renderer.setRenderTarget(saved);}
  }
  const ev=Math.log2(renderer.toneMappingExposure),delta=Math.log2(desired)-ev;
  const speed=changing?(delta>0?1.15:1.35):delta>0?stats.maxBrightenEVPerSecond:stats.maxDarkenEVPerSecond;
  const step=clamp(delta*(1-Math.exp(-dt/(changing?.35:1.05))),-speed*dt,speed*dt);
  renderer.toneMappingExposure=Math.pow(2,ev+step);
  const [minimum,maximum]=bounds();
  stats.exposure=renderer.toneMappingExposure;stats.targetExposure=desired;stats.settled=Math.abs(delta)<.055&&stats.exposure>=minimum*.999&&stats.exposure<=maximum*1.001;
  stats.status=stats.error?'meter fallback':stats.settled?'settled':'adapting';
  if(timeTransition&&(now-timeTransition.readyAt>4000||stats.settled&&now-timeTransition.readyAt>1100))timeTransition=null;
 }
 return {configure,update,beginTimeTransition,get timeTransitionActive(){return !!timeTransition},get diagnostics(){return {...stats,limits:bounds(),timeTransition:timeTransition?{...timeTransition}:null,timeChangePolicy:{stableDelayMs:60,intervalMs:100,maxBrightenEVPerSecond:1.15,maxDarkenEVPerSecond:1.35,maxDurationMs:4000},policy:'center-weighted trimmed scene luminance; bounded smooth EV adaptation'};}};
}

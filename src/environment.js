/* Outdoor model from G01; surrounding massing and skyline keep their source limits. */
function createHouseEnvironment(options){
 const scene=options.scene,renderer=options.renderer,ground=options.ground,data=window.HOUSE_SITE_ENVIRONMENT;
 const group=new THREE.Group();group.name='phmt-site-context';scene.add(group);
 const skyPalettes={morning:{zenith:'#6d9dcc',horizon:'#f6c8a8',cloud:'#ffe4d2',glow:'#ffb18b',rose:'#eaa9bb',twilight:.85},noon:{zenith:'#347fc6',horizon:'#b2d7f1',cloud:'#f7fbff',glow:'#ffe7b0',rose:'#f7fbff',twilight:0},dusk:{zenith:'#595e9c',horizon:'#f1b085',cloud:'#f3c1ae',glow:'#ff9c6c',rose:'#d995bb',twilight:1}};
 const skyUniforms={zenith:{value:new THREE.Color()},horizon:{value:new THREE.Color()},cloudColor:{value:new THREE.Color()},glowColor:{value:new THREE.Color()},roseColor:{value:new THREE.Color()},twilight:{value:0},sunDir:{value:new THREE.Vector3()},night:{value:0},clock:{value:0},clouds:{value:1},contextEnabled:{value:1},contextPanorama:{value:null},contextLights:{value:null},eyeAltitude:{value:52.5}};
 const skyMaterial=new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,toneMapped:false,uniforms:skyUniforms,
  vertexShader:'varying vec3 direction;void main(){direction=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.0);}',
  fragmentShader:`varying vec3 direction;uniform vec3 zenith,horizon,cloudColor,glowColor,roseColor,sunDir;uniform float twilight,night,clock,clouds,contextEnabled,eyeAltitude;uniform sampler2D contextPanorama,contextLights;
float hash(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float noise(vec2 p){vec2 a=floor(p),b=fract(p);b=b*b*(3.0-2.0*b);return mix(mix(hash(a),hash(a+vec2(1.0,0.0)),b.x),mix(hash(a+vec2(0.0,1.0)),hash(a+1.0),b.x),b.y);}
float fbm(vec2 p){return noise(p)*0.57+noise(p*2.03+8.1)*0.28+noise(p*4.07)*0.15;}
void main(){vec3 d=normalize(direction);float h=max(d.y,0.0);vec3 color=mix(horizon,zenith,pow(h,0.45));
float towardSun=pow(max(dot(d.xz/max(length(d.xz),.0001),sunDir.xz/max(length(sunDir.xz),.0001))*.5+.5,0.0),3.0);
float warmBand=exp(-pow((h-.075)/.22,2.0))*twilight;
color=mix(color,glowColor,warmBand*(.18+.38*towardSun));
color=mix(color,roseColor,exp(-pow((h-.27)/.19,2.0))*twilight*.22);
vec2 uv=d.xz/(0.24+h)*1.8+vec2(clock*0.003,clock*0.001);
float cloudNoise=fbm(uv)+.10*fbm(uv*2.8+12.0);
float cloud=smoothstep(0.46,0.77,cloudNoise)*smoothstep(-0.02,0.15,d.y)*clouds;
float wisps=smoothstep(.53,.72,fbm(uv*vec2(.52,2.4)+6.8))*exp(-pow((h-.24)/.20,2.0))*twilight*clouds;
vec3 cloudLight=mix(cloudColor,roseColor,twilight*(.18+.22*h));cloudLight=mix(cloudLight,glowColor,warmBand*towardSun*.48);
color=mix(color,cloudLight,max(cloud*(.84-night*.36),wisps*.43));
float s=max(dot(d,sunDir),0.0);color+=vec3(1.0,0.64,0.28)*pow(s,55.0)*(1.0-night)*0.19;color=mix(color,vec3(1.0,0.91,0.69),smoothstep(0.99975,0.99994,s)*(1.0-night));
vec3 moon=normalize(vec3(-0.42,0.57,-0.7));float m=max(dot(d,moon),0.0);color+=vec3(0.25,0.34,0.5)*pow(m,95.0)*night*0.3;color=mix(color,vec3(0.8,0.86,0.91),smoothstep(0.9997,0.99995,m)*night);
vec2 starUv=vec2(atan(d.z,d.x),asin(d.y))*260.0;vec2 cell=floor(starUv);float star=step(0.997,hash(cell))*(1.0-smoothstep(0.05,0.21,length(fract(starUv)-0.5)));color+=star*pow(night,4.0)*smoothstep(0.03,0.25,d.y)*(1.0-cloud)*vec3(0.7,0.8,1.0);
// Fixed geographic directions, with altitude correction as the viewer changes floors.
float east=d.x*0.984807753-d.z*0.173648178,north=-d.x*0.173648178-d.z*0.984807753;
float u=fract(atan(east,north)/6.283185307+0.5),altitude=d.y/max(length(d.xz),0.0001)*1200.0+eyeAltitude;
float v=clamp((altitude+120.0)/420.0,0.001,0.999);vec4 urban=texture2D(contextPanorama,vec2(u,v));
float mask=urban.a*contextEnabled*(1.0-smoothstep(297.0,300.0,altitude))*(1.0-smoothstep(160.0,300.0,eyeAltitude));
vec3 urbanLinear=pow(max(urban.rgb,vec3(0.0)),vec3(2.2));
vec3 distant=mix(mix(urbanLinear,horizon,0.28),urbanLinear*0.10+horizon*0.40,night);
distant+=pow(texture2D(contextLights,vec2(u,v)).rgb,vec3(2.2))*night*0.36;
color=mix(color,distant,mask);gl_FragColor=vec4(color,1.0);
#include <encodings_fragment>
}`});
 const sky=new THREE.Mesh(new THREE.SphereGeometry(420,32,16),skyMaterial);sky.frustumCulled=false;sky.renderOrder=-100;scene.add(sky);

 const siteContext=createHouseSiteContext({renderer,data,group,mobile:options.mobile});
 // A repeat-wrapped, seam-safe elevation panorama on the 420m sky sphere.
 // This is a reference-led synthesized skyline, not a stretched aerial photograph.
 const [width,height]=data.horizon.panoramaSize.map(n=>options.mobile?n/2:n),canvas=document.createElement('canvas'),lights=document.createElement('canvas');canvas.width=lights.width=width;canvas.height=lights.height=height;
 const c=canvas.getContext('2d'),e=lights.getContext('2d');e.fillStyle='#000';e.fillRect(0,0,width,height);
 const y=alt=>(300-alt)/420*height,bearing=deg=>(deg+180)/360*width;
 c.fillStyle='#8d9d95';c.fillRect(0,y(0),width,height-y(0));
 for(let layer=0;layer<3;layer++){c.fillStyle=['#a7b6b7','#95aaa7','#829b92'][layer];c.beginPath();c.moveTo(0,height);for(let i=0;i<=width;i++){const angle=i/width*360-180;let h=0;for(const m of data.horizon.mountains){const delta=((angle-m.bearing+540)%360)-180;h+=m.height*(1-layer*.21)*Math.exp(-delta*delta/(m.width*m.width*.44));}h*=.78+.11*Math.sin(angle*Math.PI/180*7+layer)+.06*Math.sin(angle*Math.PI/180*19);c.lineTo(i,y(h));}c.lineTo(width,height);c.closePath();c.fill();}
 let seed=116813;function random(){seed=(seed*1664525+1013904223)>>>0;return seed/4294967296;}
 for(const band of data.horizon.cityBands){for(let n=0;n<38;n++){const angle=band.bearing+(random()-.5)*band.width,x=bearing(angle),w=3+random()*8,h=band.height*(.26+random()*.75),top=y(h),bottom=y(0);c.fillStyle=['#849994','#8fa39f','#9bafaa'][n%3];for(const shift of [-width,0,width]){c.fillRect(x+shift,top,w,bottom-top);c.fillStyle='rgba(62,85,88,.22)';c.fillRect(x+shift+1,top+2,1,bottom-top-2);for(let yy=top+4;yy<bottom-2;yy+=5)for(let xx=1;xx<w-1;xx+=3){c.fillStyle='#607e82';c.fillRect(x+shift+xx,yy,1,2);if(random()>.82){e.fillStyle=random()>.5?'#d7b47d':'#9cb6bd';e.fillRect(x+shift+xx,yy,1,2);}}}}}
 const panorama=new THREE.CanvasTexture(canvas),emissive=new THREE.CanvasTexture(lights);for(const texture of [panorama,emissive]){texture.wrapS=THREE.RepeatWrapping;texture.wrapT=THREE.ClampToEdgeWrapping;texture.minFilter=THREE.LinearFilter;texture.magFilter=THREE.LinearFilter;texture.generateMipmaps=false;texture.encoding=THREE.LinearEncoding;}
 skyUniforms.contextPanorama.value=panorama;skyUniforms.contextLights.value=emissive;
 ground.scale.set(10,1,10);ground.receiveShadow=false;
 let preset=null,view='orbit',floorLevel=18,storeyHeight=3,elevation=51;
 const color=hex=>new THREE.Color(hex).convertSRGBToLinear();
 function setElevation(floor,height){floorLevel=floor;storeyHeight=height;elevation=(floor-1)*height;siteContext.setElevation(floor,height);ground.position.y=-.32-elevation;}
 function update(p,mode){preset=p;view=mode;const plan=mode==='plan',context=document.getElementById('showContext').checked;sky.visible=!plan;group.visible=!plan&&context;skyUniforms.contextEnabled.value=context?1:0;
  // The mapped ground and its outer ring own the terrain when context is on.
  // Keep the legacy platform only for the plan / context-off fallback.
  ground.visible=plan||!context;
  scene.background=new THREE.Color(plan?'#edf2ef':p.horizon);scene.fog=plan?null:new THREE.FogExp2(color(p.fog),p.id==='night'?.0018:.00125);
  const palette=skyPalettes[p.id];ground.material.color.copy(color(plan?'#e7ecea':'#a0ad98'));skyUniforms.zenith.value.copy(color(palette?.zenith||p.zenith));skyUniforms.horizon.value.copy(color(palette?.horizon||p.horizon));skyUniforms.cloudColor.value.copy(color(palette?.cloud||p.cloud));skyUniforms.glowColor.value.copy(color(palette?.glow||p.horizon));skyUniforms.roseColor.value.copy(color(palette?.rose||p.cloud));skyUniforms.twilight.value=palette?.twilight||0;skyUniforms.sunDir.value.fromArray(p.direction);skyUniforms.night.value=p.night;skyUniforms.clouds.value=document.getElementById('showClouds').checked?1:0;siteContext.update(p,mode);
 }
 function tick(time,camera){sky.position.copy(camera.position);skyUniforms.clock.value=time/1000;skyUniforms.eyeAltitude.value=elevation+camera.position.y;}
 return {update,tick,setElevation,setSide:side=>siteContext.setSide(side),setLocation:id=>siteContext.setLocation(id),setOverview:value=>siteContext.setOverview(value),get bounds(){return siteContext.bounds;},localPoint:(...args)=>siteContext.localPoint(...args),get diagnostics(){return {...siteContext.diagnostics,visible:group.visible,sky:sky.visible,clouds:skyUniforms.clouds.value,preset:preset&&preset.id,floor:floorLevel,storeyHeight,elevation,contextOffset:group.position.y,groundHeight:ground.position.y,panorama:{radius:420,size:[width,height],projectionRadius:1200,eyeAltitude:skyUniforms.eyeAltitude.value,enabled:skyUniforms.contextEnabled.value===1,realPhoto:false,source:'P01 directional city/mountain synthesis',seamWrapped:true},texturesReady:2};}};
}

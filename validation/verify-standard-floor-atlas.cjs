const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE||'playwright');
const root=path.resolve(__dirname,'..'),lib=path.join(root,'references/phmt/standard-floor-cad-20261207');
const base=process.env.ATLAS_BASE||pathToFileURL(lib+'/').href;
const overlap=(a,b)=>Math.min(a.right,b.right)-Math.max(a.left,b.left)>.3&&Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>.3;
(async()=>{const b=await chromium.launch({headless:true,executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe'});const report={base,drawings:[],pages:[],errors:[],offsiteRequests:[]};try{
 const p=await b.newPage({viewport:{width:1600,height:1100}});
 p.on('pageerror',e=>report.errors.push(String(e)));p.on('request',r=>{if(/^https?:/.test(r.url())&&new URL(r.url()).host!==new URL(base).host)report.offsiteRequests.push(r.url())});
 for(const code of JSON.parse(fs.readFileSync(path.join(lib,'manifest.json'),'utf8')).drawings.map(x=>x.code)){
  await p.goto(new URL('drawings/'+code+'.svg',base).href);await p.evaluate(()=>document.fonts.ready);
  const state=await p.evaluate(()=>{
   const box=e=>{const q=e.getBBox(),m=e.getScreenCTM(),pts=[[q.x,q.y],[q.x+q.width,q.y+q.height]].map(([x,y])=>new DOMPoint(x,y).matrixTransform(m));return {left:Math.min(...pts.map(p=>p.x)),right:Math.max(...pts.map(p=>p.x)),top:Math.min(...pts.map(p=>p.y)),bottom:Math.max(...pts.map(p=>p.y))}};
   const labels=[...document.querySelectorAll('text')].map(e=>({text:e.textContent,role:e.dataset.role,box:box(e)}));
   const clipped=[];
   for(const e of document.querySelectorAll('[data-role="plan"] text')){const r=box(e),v=e.closest('svg').getBoundingClientRect();if(r.left<v.left-.1||r.top<v.top-.1||r.right>v.right+.1||r.bottom>v.bottom+.1)clipped.push(e.textContent)}
   const wallHits=[];const plan=document.querySelector('[data-role="plan"]');
   const walls=[...document.querySelectorAll('#cad-linework path')].filter(x=>['#34454f','#303c43','#277796'].includes(x.getAttribute('stroke'))||['#34454f','#303c43'].includes(x.getAttribute('fill')));
   for(const e of document.querySelectorAll('#room-labels text')){
    const q=e.getBBox();let hit=false;
    for(const w of walls){const wb=w.getBBox();if(wb.x>q.x+q.width||wb.x+wb.width<q.x||wb.y>q.y+q.height||wb.y+wb.height<q.y)continue;
     // Sample the actual painted path in SVG coordinates. Outline-box overlap
     // alone would incorrectly flag a label inside an empty door arc rectangle.
     const filled=w.getAttribute('fill')!=='none'&&w.getAttribute('fill')!==null;
     for(let iy=0;iy<=4&&!hit;iy++)for(let ix=0;ix<=6&&!hit;ix++){
      const pt=new DOMPoint(q.x+q.width*ix/6,q.y+q.height*iy/4);
      if((filled&&w.isPointInFill(pt))||w.isPointInStroke(pt))hit=true;
     }
     if(hit)break;
    }
    if(hit)wallHits.push(e.textContent);
   }
   return {labels,clipped,wallHits,rasterImages:document.querySelectorAll('image').length,paths:document.querySelectorAll('#cad-linework path').length};
  });
  const clashes=[];for(let i=0;i<state.labels.length;i++)for(let j=i+1;j<state.labels.length;j++)if(overlap(state.labels[i].box,state.labels[j].box))clashes.push([state.labels[i].text,state.labels[j].text]);
  const overflow=state.labels.filter(x=>x.box.left<24-.5||x.box.top<24-.5||x.box.right>1576+.5||x.box.bottom>1076+.5).map(x=>x.text);
  report.drawings.push({code,textCount:state.labels.length,vectorPaths:state.paths,rasterImages:state.rasterImages,clippedText:state.clipped,textOverlaps:clashes,textOutsideFrame:overflow,roomLabelPaintIntersections:state.wallHits});
 }
 for(const file of ['index.html','s/CAD-01.html'])for(const width of [1440,390,320,740]){
  await p.setViewportSize({width,height:900});await p.goto(new URL(file,base).href);await p.evaluate(()=>{document.querySelectorAll('img').forEach(i=>i.loading='eager');return document.fonts.ready});await p.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth));
  report.pages.push(await p.evaluate(({file,width})=>({file,width,scrollWidth:document.documentElement.scrollWidth,brokenImages:[...document.images].filter(i=>!i.naturalWidth).length,title:document.title}),{file,width}));
 }
 const out=path.join(root,'validation/standard-floor-atlas-'+(process.env.ATLAS_BASE?'public':'local')+'.json');fs.writeFileSync(out,JSON.stringify(report,null,2)+'\n');
 const failed=report.drawings.filter(x=>x.clippedText.length||x.textOverlaps.length||x.textOutsideFrame.length||x.roomLabelPaintIntersections.length||x.rasterImages).concat(report.pages.filter(x=>x.scrollWidth>x.width||x.brokenImages));
 console.log(JSON.stringify({drawings:report.drawings.length,pageStates:report.pages.length,errors:report.errors,offsiteRequests:report.offsiteRequests,failed},null,2));if(failed.length||report.errors.length||report.offsiteRequests.length)process.exitCode=1;
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});

/* Check actual font bounds against artwork; review the rendered pages too. */
const fs=require('fs'),path=require('path'),assert=require('assert/strict'),crypto=require('crypto');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE);
const root=path.resolve(__dirname,'..'),lib=path.join(root,'docs/library/current-atlas-20261202');
const base=process.env.CURRENT_ATLAS_URL||'http://127.0.0.1:8882/docs/library/current-atlas-20261202/';
const output=process.env.DRAFTING_REPORT||'validation/atlas-drafting-local.json';
const report={date:'2026-12-08',url:base,drawings:[],errors:[],result:'running'};
(async()=>{try{
 const data=JSON.parse(fs.readFileSync(path.join(lib,'manifest.json'))),provenance=JSON.parse(fs.readFileSync(path.join(lib,'drawing-provenance.json')));
 assert.equal(provenance.assets.length,13);
 const browser=await chromium.launch({headless:true,executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe'});
 try{const p=await browser.newPage({viewport:{width:1600,height:1100}});p.on('pageerror',e=>report.errors.push(e.message));
 for(const d of data.drawings){
  await p.goto(new URL(d.svg,base).href);await p.evaluate(()=>document.fonts.ready);await p.waitForFunction(()=>[...document.querySelectorAll('image')].every(e=>e.getAttribute('href')?.startsWith('data:image/jpeg;base64,')));
  const check=await p.evaluate(()=>{
   const box=e=>{const b=e.getBoundingClientRect();return {left:b.left,top:b.top,right:b.right,bottom:b.bottom}};
   const overlap=(a,b,pad=0)=>Math.min(a.right,b.right)-Math.max(a.left,b.left)>pad&&Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top)>pad;
   const texts=[...document.querySelectorAll('text')].filter(e=>e.textContent.trim()),images=[...document.querySelectorAll('image')];
   const textText=[];for(let i=0;i<texts.length;i++)for(let j=i+1;j<texts.length;j++)if(overlap(box(texts[i]),box(texts[j]),1.2))textText.push([texts[i].textContent,texts[j].textContent]);
   const textImage=[];for(const t of texts)for(const image of images)if(overlap(box(t),box(image),.5))textImage.push([t.textContent,image.dataset.sourceImage]);
   const geometry=[...document.querySelectorAll('[data-layer="walls"] [data-protected-content],[data-layer="windows"] [data-protected-content],[data-layer="source-black"] [data-protected-content],[data-layer="doors"] [data-protected-content]')];
   const cadLabelHits=[];
   const cadPaths=[...document.querySelectorAll('#cad-linework path')].filter(w=>['#34454f','#303c43','#277796'].includes(w.getAttribute('stroke'))||['#34454f','#303c43'].includes(w.getAttribute('fill')));
   for(const label of document.querySelectorAll('#room-labels text,[data-text-role="cad-opening-key"]')){
    const a=box(label);let hit=false;
    for(const w of cadPaths){const b=box(w);if(!overlap(a,b,0))continue;const inv=w.getScreenCTM().inverse();const filled=w.getAttribute('fill')&&w.getAttribute('fill')!=='none';
     for(let iy=0;iy<=4&&!hit;iy++)for(let ix=0;ix<=6&&!hit;ix++){
      const q=new DOMPoint(a.left+(a.right-a.left)*ix/6,a.top+(a.bottom-a.top)*iy/4).matrixTransform(inv);
      if((filled&&w.isPointInFill(q))||w.isPointInStroke(q))hit=true;
     }
     if(hit)break;
    }
    if(hit)cadLabelHits.push(label.textContent);
   }
   const roomGeometry=[];for(const t of texts.filter(t=>t.dataset.textRole==='room-label'))for(const g of geometry){const a=box(t),b=box(g);if(overlap(a,{left:b.left-1,top:b.top-1,right:b.right+1,bottom:b.bottom+1},1))roomGeometry.push([t.textContent,g.dataset.wall||g.dataset.sourceBlack||g.tagName]);}
   const outlineLabels=[];for(const t of texts)for(const g of document.querySelectorAll('polygon[data-protected-content]'))if(overlap(box(t),box(g),.5))outlineLabels.push(t.textContent);
   const keyWall=[];for(const t of texts.filter(t=>t.dataset.textRole==='opening-key'))for(const w of document.querySelectorAll('[data-inset-wall]'))if(overlap(box(t),box(w),.5))keyWall.push(t.textContent);
   const outside=texts.filter(e=>{const b=box(e);return b.left<24||b.top<24||b.right>1576||b.bottom>1076}).map(e=>e.textContent);
   return {texts:texts.length,sourceImages:images.map(e=>({name:e.dataset.sourceImage,page:Number(e.dataset.sourcePage),xref:Number(e.dataset.sourceXref),mirrored:e.dataset.imageMirrored==='true'})),textText,textImage,roomGeometry,cadLabelHits,outlineLabels,keyWall,outside};
  });
  report.drawings.push({id:d.id,...check});
  assert.deepEqual(check.cadLabelHits,[],d.id+' CAD label intersects painted wall/door');assert.deepEqual(check.textText,[],d.id+' text collisions');assert.deepEqual(check.textImage,[],d.id+' text over source artwork');assert.deepEqual(check.roomGeometry,[],d.id+' room label over wall/door');assert.deepEqual(check.outlineLabels,[],d.id+' annotation over building outline');assert.deepEqual(check.keyWall,[],d.id+' plan key over wall');assert.deepEqual(check.outside,[],d.id+' outside frame');
  for(const img of check.sourceImages){const asset=provenance.assets.find(a=>a.name===img.name);assert(asset);assert.equal(img.xref,asset.xref);assert.equal(img.page,asset.page)}
 }
 for(const width of [1280,390,320,740]){await p.setViewportSize({width,height:width===740?360:900});await p.goto(base);await p.evaluate(()=>document.fonts.ready);assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);assert.equal(await p.locator('.drawing-zoom').count(),data.drawings.length);assert.equal(await p.locator('a[download][href$=".dxf"]').count(),10)}
 report.notesDoNotCoverArtwork=true;report.textCollisions=0;report.wallDoorLabelCollisions=0;report.sourcesReconciled=13;report.editableCadDownloads=10;
 }finally{await browser.close()}
 assert.deepEqual(report.errors,[]);report.result='passed';console.log('22 plates: no text overlaps, artwork overlays, wall/door labels or frame overflow; 13 source extracts; 10 CAD downloads');
 }finally{fs.writeFileSync(output,JSON.stringify(report,null,2)+'\n')}})().catch(e=>{console.error(e);process.exitCode=1});

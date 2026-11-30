/* Check privacy removals and real offline viewer behavior; never log raw PII. */
const fs=require('fs'),path=require('path'),crypto=require('crypto'),assert=require('assert/strict');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE);
const root=path.resolve(__dirname,'..'),base=process.env.PRIVACY_HOUSE_URL||'http://127.0.0.1:8879/docs/';
const report={date:'2026-11-30',viewer:[],errors:[],removedPaths:[],result:'running'};
const policy=JSON.parse(fs.readFileSync(path.join(root,'scripts/privacy-blocked-paths.json'))),banned=policy.paths;
(async()=>{try{
for(const file of banned){assert(!fs.existsSync(path.join(root,file)),file);report.removedPaths.push(file)}
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const praise=fs.readFileSync(path.join(root,'assets/wechat-appreciation.png'));
assert.equal(hash(praise),policy.allowedAccountImageSha256);
report.appreciationCodePreserved=true;
const source=fs.readFileSync(path.join(root,'docs/index.html'),'utf8');assert(source.includes(praise.toString('base64')));
const browser=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true,args:['--enable-unsafe-swiftshader']});
try{for(const mobile of [false,true]){
const context=await browser.newContext({viewport:{width:mobile?390:1280,height:mobile?844:900},...(mobile?{isMobile:true,hasTouch:true,userAgent:'Mozilla/5.0 Mobile MicroMessenger/8.0.50'}:{})});
const p=await context.newPage(),requests=[];p.setDefaultTimeout(120000);p.setDefaultNavigationTimeout(180000);p.on('pageerror',e=>report.errors.push(e.message));p.on('request',r=>{if(!r.url().startsWith(new URL(base).origin)&&!r.url().startsWith('data:')&&!r.url().startsWith('blob:'))requests.push(r.url())});
await p.goto(base+'?decor=a');await p.waitForFunction(()=>houseBoot.ready&&houseViewer.bakedMaps[0]===219&&houseViewer.rebuiltAssets.texturesReady===13);
const state=await p.evaluate(()=>({roofGaps:houseViewer.roofCoverage().gaps,bake:houseBakeSource(),profile:houseViewer.buildingProfile,overflow:document.documentElement.scrollWidth>innerWidth,code:document.querySelector('#appreciationDialog img').complete}));
assert.equal(JSON.stringify(state.bake),JSON.stringify(JSON.parse(fs.readFileSync(path.join(root,'src/bake-source.json')))));assert.equal(state.roofGaps,0);assert.equal(state.overflow,false);assert(state.code);assert.deepEqual(requests,[]);
report.viewer.push({mobile,loadedMaps:219,pbrTextures:13,roofGaps:0,architecturalSnapshotPreserved:true,appreciationCodeLoaded:true,externalRequests:0,overflow:false});await context.close();
}}finally{await browser.close()}
assert.deepEqual(report.errors,[]);report.result='passed';
}finally{fs.writeFileSync(path.join(root,process.env.PRIVACY_EVIDENCE||'validation/privacy-local.json'),JSON.stringify(report,null,2)+'\n')}})().catch(e=>{console.error(e.message);process.exitCode=1});

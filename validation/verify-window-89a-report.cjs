const fs=require('fs'),path=require('path'),assert=require('assert/strict'),crypto=require('crypto');
const {chromium}=require(process.env.PLAYWRIGHT_MODULE),root=path.resolve(__dirname,'..'),url=process.env.WINDOW_REPORT_URL||'http://127.0.0.1:8883/docs/quality-report/window-89a.html';
(async()=>{const report={date:'2026-12-01',url,resources:[],cases:[],errors:[],result:'pending'};try{
 const data=JSON.parse(fs.readFileSync(path.join(root,'docs/quality-report/window-89a/manifest.json')));
 for(const [name,hash]of Object.entries(data.images)){const r=await fetch(new URL('window-89a/'+name,url));assert.equal(r.status,200);assert.equal(crypto.createHash('sha256').update(Buffer.from(await r.arrayBuffer())).digest('hex'),hash);report.resources.push(name)}
 const b=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});try{
 for(const width of [1280,390]){const p=await b.newPage({viewport:{width,height:900}});p.on('pageerror',e=>report.errors.push(e.message));await p.goto(url);
 for(const device of ['pc','mobile'])for(const view of ['exterior','interior','junction'])for(const time of ['noon','night']){
  for(const [id,value]of Object.entries({device,view,time}))await p.selectOption('#'+id,value);
  await p.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth));
  assert.equal(await p.locator('#after').getAttribute('src'),`window-89a/after-${device}-${view}-${time}.webp`);
 }
 assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);
 for(const href of await p.locator('a').evaluateAll(as=>as.map(a=>a.href)))assert.equal((await p.request.head(href)).status(),200,href);
 report.cases.push({width,selections:12,links:'passed',overflow:false});await p.close();}
 }finally{await b.close()}
 assert.deepEqual(report.errors,[]);report.result='passed';
 }finally{fs.writeFileSync(path.join(root,process.env.WINDOW_REPORT_EVIDENCE||'validation/window-89a-report-local.json'),JSON.stringify(report,null,2)+'\n')}})().catch(e=>{console.error(e);process.exitCode=1});

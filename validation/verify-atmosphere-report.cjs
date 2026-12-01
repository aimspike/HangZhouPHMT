const fs=require('fs'),assert=require('assert'),crypto=require('crypto'),path=require('path'),{chromium}=require(process.env.PLAYWRIGHT_MODULE);
const base=process.env.REPORT_URL||'http://127.0.0.1:8887/docs/quality-report/atmosphere.html',report={url:base,cases:[],errors:[],assets:[],result:'pending'};
(async()=>{const b=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});try{
const response=await fetch(new URL('atmosphere/captures.json',base)),manifest=await response.json();assert.equal(manifest.records.length,102);
for(const width of [1280,390]){const p=await b.newPage({viewport:{width,height:900}});p.on('pageerror',e=>report.errors.push(e.message));await p.goto(base);const c={width,comparisons:0};
 for(const r of manifest.records){for(const id of ['device','room','time','lights'])await p.locator('#'+id).selectOption(r[id]);await p.waitForFunction(()=>['before','after'].every(id=>{const i=document.getElementById(id);return i.complete&&i.naturalWidth>0}));assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));for(const stage of ['before','after']){const img=p.locator('#'+stage);assert((await img.getAttribute('src')).endsWith(r[stage]));assert((await p.locator('#'+stage+'Link').getAttribute('href')).endsWith(r[stage]));}c.comparisons++;}
 report.cases.push(c);await p.close();}
const files=['atmosphere.html','atmosphere/captures.json','atmosphere/exposure-overview.jpg','atmosphere/details-overview.jpg',...manifest.records.flatMap(r=>['atmosphere/'+r.before,'atmosphere/'+r.after])];
for(const relative of files){const local=fs.readFileSync(path.join('docs/quality-report',relative)),remote=Buffer.from(await(await fetch(new URL(relative,base))).arrayBuffer());assert(remote.equals(local),relative+' remote differs');report.assets.push({file:relative,bytes:local.length,sha256:crypto.createHash('sha256').update(local).digest('hex')});}
assert.deepEqual(report.errors,[]);report.result='passed';
}finally{fs.writeFileSync(process.env.REPORT_EVIDENCE||'validation/atmosphere-report.json',JSON.stringify(report,null,2)+'\n');await b.close()}})().catch(e=>{console.error(e);process.exit(1)});

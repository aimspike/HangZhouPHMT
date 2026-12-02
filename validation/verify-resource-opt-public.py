"""Verify deployed shells, all versioned assets and real encoded resource bodies."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
import hashlib,json,urllib.request,gzip,os,time
ROOT=Path(__file__).resolve().parents[1];BASE='https://aimspike.github.io/HangZhouPHMT/preview/main/'
expected=os.environ['RESOURCE_EXPECTED_SHA']
report={'base':BASE,'expectedCommit':expected,'documents':[],'assets':[],'wireSamples':[],'errors':[]}
def get(relative):
    for retry in range(3):
        try:
            req=urllib.request.Request(BASE+relative,headers={'Accept-Encoding':'gzip','User-Agent':'PHMT-resource-v2-validation'})
            with urllib.request.urlopen(req,timeout=40) as r:
                wire=r.read();encoding=r.headers.get('Content-Encoding','identity');body=gzip.decompress(wire) if encoding=='gzip' else wire
                return body,{'wireBytes':len(wire),'decodedBytes':len(body),'encoding':encoding,'contentType':r.headers.get('Content-Type'),'status':r.status}
        except Exception:
            if retry==2:raise
            time.sleep(1+retry)
inventory=json.loads((ROOT/'docs/resource-inventory.json').read_text())['assets']
try:
    meta=json.loads(get('deployment.json?verify='+expected)[0]);assert meta=={'branch':'main','commit':expected};report['deployment']=meta
    import sys
    sys.path.insert(0,str(ROOT/'scripts'));from assemble_pages import preview_document
    for relative in ['','apartments/b/','apartments/c/']:
        body,info=get(relative);wanted=preview_document(ROOT/'docs'/relative,'main','main').encode();assert body==wanted,relative
        report['documents'].append({'path':relative+'index.html','sha256':hashlib.sha256(body).hexdigest(),**info})
    for name in ['resource-inventory.json','resource-sw.js']:
        body,_=get(name);assert body==(ROOT/'docs'/name).read_bytes(),name
    def check(item):
        name,record=item;body,info=get('runtime/'+name)
        assert len(body)==record['bytes'] and hashlib.sha256(body).hexdigest()==record['sha256'],name
        return {'file':name,'bytes':len(body),'sha256':record['sha256'],**info}
    with ThreadPoolExecutor(max_workers=6) as pool:
        for future in as_completed([pool.submit(check,item) for item in inventory.items()]):
            report['assets'].append(future.result())
            if len(report['assets'])%300==0:print('Matched',len(report['assets']),flush=True)
    for category,prefix in [('model','model-sofa-mobile-'),('indices','furniture-a-mobile-'),('common','common-'),('fallback','fallback-base-')]:
        row=next(r for r in report['assets'] if r['file'].startswith(prefix));report['wireSamples'].append({'category':category,**row})
    report['totalBytes']=sum(v['bytes'] for v in inventory.values())
    release,_=get('../../deployment.json');report['release']=json.loads(release);assert report['release']['commit']=='640878b81259a5eceeb9f7caa5a9b27c6b33ae07'
    report['result']='passed'
finally:
    (ROOT/'validation/resource-opt-public-assets.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print('Public resource v2 verified',len(report['assets']),report.get('totalBytes'),flush=True)

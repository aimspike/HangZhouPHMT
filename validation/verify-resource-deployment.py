"""Verify all public content-addressed assets against the committed inventory."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
import gzip,hashlib,json,os,sys,time,urllib.request
ROOT=Path(__file__).resolve().parents[1];BASE='https://aimspike.github.io/HangZhouPHMT/preview/main/'
inventory=json.loads((ROOT/'docs/resource-inventory.json').read_text(encoding='utf-8'))
report={'base':BASE,'assets':[],'errors':[]}
def get(relative):
    request=urllib.request.Request(BASE+relative,headers={'Accept-Encoding':'gzip','User-Agent':'PHMT-resource-validation','Cache-Control':'no-cache'})
    with urllib.request.urlopen(request,timeout=45) as response:
        assert response.status==200
        body=response.read()
        if response.headers.get('Content-Encoding')=='gzip':body=gzip.decompress(body)
        return body
def check(item):
    name,record=item;body=get('runtime/'+name)
    assert len(body)==record['bytes'] and hashlib.sha256(body).hexdigest()==record['sha256'],name
    return {'file':name,'bytes':len(body),'sha256':record['sha256']}
try:
    expected=sys.argv[1];metadata=json.loads(get('deployment.json?resource='+expected));assert metadata=={'branch':'main','commit':expected};report['deployment']=metadata
    for name in ['resource-inventory.json','resource-sw.js']:
        assert get(name)==(ROOT/'docs'/name).read_bytes(),name
    with ThreadPoolExecutor(max_workers=6) as pool:
        for future in as_completed([pool.submit(check,item) for item in inventory['assets'].items()]):
            report['assets'].append(future.result())
            if len(report['assets'])%200==0:print('Matched public resources',len(report['assets']),flush=True)
    report['totalBytes']=sum(r['bytes'] for r in report['assets']);report['result']='passed'
finally:
    (ROOT/os.environ.get('RESOURCE_DEPLOYMENT_REPORT','validation/resource-deployment-assets.json')).write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8',newline='\n')
print('All public resources matched',len(report['assets']),report.get('totalBytes'),flush=True)

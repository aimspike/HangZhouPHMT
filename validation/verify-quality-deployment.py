"""Match public preview shells, all addressed resources and release metadata."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
import urllib.request,gzip,json,hashlib,time,os
ROOT=Path(__file__).resolve().parents[1];BASE='https://aimspike.github.io/HangZhouPHMT/preview/main/';COMMIT=os.environ['DEPLOYMENT_COMMIT']
assert len(COMMIT)==40 and all(c in '0123456789abcdef' for c in COMMIT)
report={'url':BASE,'commit':COMMIT,'shells':[],'assets':[],'errors':[]}
def get(relative):
    error=None
    for attempt in range(4):
        try:
            request=urllib.request.Request(BASE+relative,headers={'Accept-Encoding':'gzip','User-Agent':'PHMT-quality-validation','Cache-Control':'no-cache'})
            with urllib.request.urlopen(request,timeout=60) as response:
                assert response.status==200
                raw=response.read();encoding=response.headers.get('Content-Encoding');body=gzip.decompress(raw) if encoding=='gzip' else raw
                return body,{'encoding':encoding,'encodedBodyBytes':len(raw),'contentType':response.headers.get('Content-Type'),'contentLength':response.headers.get('Content-Length')}
        except Exception as e:
            error=e
            if attempt<3:time.sleep(1+attempt*2)
    raise RuntimeError(f'{relative}: {error}')
def sha(body):return hashlib.sha256(body).hexdigest()
def normal(body):return body.replace(b'\r\n',b'\n')
try:
    deployment=json.loads(get('deployment.json?quality='+COMMIT)[0]);assert deployment=={'branch':'main','commit':COMMIT};report['deployment']=deployment
    for name in ['index.html','apartments/b/index.html','apartments/c/index.html']:
        expected=(ROOT/'docs'/name).read_text(encoding='utf-8').replace("prefix='house89a.settings.v1.'","prefix='house89a.preview.main.settings.v1.'").replace('<title>','<meta name="robots" content="noindex, nofollow">\n<title>[main 测试] ',1).encode()
        actual,headers=get(name+'?quality='+COMMIT);assert normal(actual)==normal(expected),name
        report['shells'].append({'file':name,'sha256':sha(normal(actual)),**headers})
    for name in ['resource-inventory.json','resource-sw.js']:
        actual,headers=get(name+'?quality='+COMMIT);assert normal(actual)==normal((ROOT/'docs'/name).read_bytes()),name
    entries=list(json.loads((ROOT/'docs/resource-inventory.json').read_text())['assets'].items())
    def check(item):
        name,expected=item;body,headers=get('runtime/'+name)
        assert len(body)==expected['bytes'] and sha(body)==expected['sha256'],name
        return {'file':name,'bytes':len(body),'sha256':sha(body),**headers}
    with ThreadPoolExecutor(max_workers=4) as pool:
        for future in as_completed([pool.submit(check,item) for item in entries]):
            report['assets'].append(future.result())
            if len(report['assets'])%200==0:print('Matched public assets',len(report['assets']),flush=True)
    release=json.loads(get('../../deployment.json?quality='+COMMIT)[0]);assert release=={'branch':'release','commit':'640878b81259a5eceeb9f7caa5a9b27c6b33ae07'}
    report['releaseUnchanged']=release;report['totalBytes']=sum(v['bytes'] for v in report['assets']);report['encodedResponseBodyBytes']=sum(v['encodedBodyBytes'] for v in report['assets']);report['assets'].sort(key=lambda v:v['file']);report['result']='passed';print('All public resources matched',len(entries),report['totalBytes'],flush=True)
except Exception as e:report['errors'].append(str(e));raise
finally:(ROOT/'validation/quality-deployment-assets.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8',newline='\n')

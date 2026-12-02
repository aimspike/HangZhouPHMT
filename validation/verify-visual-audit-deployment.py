"""Verify the deployed three-document main preview against Pages assembly."""
from pathlib import Path
import gzip,hashlib,json,os,subprocess,sys,time,urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from assemble_pages import preview_document
BASE='https://aimspike.github.io/HangZhouPHMT/'
report={'base':BASE,'documents':[],'errors':[]}

def download(path):
    request=urllib.request.Request(BASE+path,headers={'Cache-Control':'no-cache','User-Agent':'PHMT-audit-verification','Accept-Encoding':'gzip'})
    started=time.monotonic()
    with urllib.request.urlopen(request,timeout=30) as response:
        assert response.status==200
        chunks=[]
        while chunk:=response.read(1024*1024):
            chunks.append(chunk)
            if time.monotonic()-started>180:raise TimeoutError(path+' total download exceeded 180 seconds')
        body=b''.join(chunks)
        return gzip.decompress(body) if response.headers.get('Content-Encoding')=='gzip' else body

def verify_document(relative):
    print('Comparing',relative+'index.html',flush=True)
    local=preview_document(ROOT/'docs'/relative,'main','main').encode('utf-8')
    remote=download('preview/main/'+relative+'index.html?audit='+expected[:12])
    assert local==remote,relative+' HTML differs from Pages assembly'
    result={'path':relative+'index.html','bytes':len(remote),'sha256':hashlib.sha256(remote).hexdigest()}
    print('Matched',result,flush=True)
    return result

try:
    expected=sys.argv[1] if len(sys.argv)>1 else subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    metadata=json.loads(download('preview/main/deployment.json?audit='+expected[:12]));report['main']=metadata
    assert metadata=={'branch':'main','commit':expected},metadata
    with ThreadPoolExecutor(max_workers=3) as pool:
        report['documents']=list(pool.map(verify_document,['','apartments/b/','apartments/c/']))
    for path,branch,sha in [('', 'release','640878b81259a5eceeb9f7caa5a9b27c6b33ae07'),('preview/render-quality/','feature/render-quality','2bbbfe1c13700cc27f86f6b1c363ddb5d8dd25e4')]:
        metadata=json.loads(download(path+'deployment.json?audit='+expected[:12]));assert metadata=={'branch':branch,'commit':sha},metadata;report[branch]=metadata
    report['result']='passed'
finally:
    (ROOT/os.environ.get('DEPLOYMENT_REPORT','validation/visual-audit-deployment.json')).write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))

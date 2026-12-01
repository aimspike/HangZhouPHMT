"""Verify the deployed three-document main preview against Pages assembly."""
from pathlib import Path
import hashlib,json,subprocess,sys,time,urllib.request

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from assemble_pages import preview_document
BASE='https://aimspike.github.io/HangZhouPHMT/'
report={'base':BASE,'documents':[],'errors':[]}

def download(path):
    request=urllib.request.Request(BASE+path,headers={'Cache-Control':'no-cache','User-Agent':'PHMT-audit-verification'})
    with urllib.request.urlopen(request,timeout=180) as response:
        assert response.status==200
        return response.read()

try:
    expected=sys.argv[1] if len(sys.argv)>1 else subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    metadata=json.loads(download('preview/main/deployment.json?audit='+expected[:12]));report['main']=metadata
    assert metadata=={'branch':'main','commit':expected},metadata
    for relative in ['', 'apartments/b/', 'apartments/c/']:
        local=preview_document(ROOT/'docs'/relative,'main','main').encode('utf-8')
        remote=download('preview/main/'+relative+'index.html?audit='+expected[:12])
        assert local==remote,relative+' HTML differs from Pages assembly'
        report['documents'].append({'path':relative+'index.html','bytes':len(remote),'sha256':hashlib.sha256(remote).hexdigest()})
    for path,branch,sha in [('', 'release','640878b81259a5eceeb9f7caa5a9b27c6b33ae07'),('preview/render-quality/','feature/render-quality','2bbbfe1c13700cc27f86f6b1c363ddb5d8dd25e4')]:
        metadata=json.loads(download(path+'deployment.json?audit='+expected[:12]));assert metadata=={'branch':branch,'commit':sha},metadata;report[branch]=metadata
    report['result']='passed'
finally:
    (ROOT/'validation/visual-audit-deployment.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))

"""Verify transport PNG choices against every canonical image, including 16-bit byte planes."""
from pathlib import Path
import base64,hashlib,io,json,re,sys
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from split_resources import png_transport
from lighting_package import png_bytes
inventory=json.loads((ROOT/'docs/resource-inventory.json').read_text())['assets']
sources=[ROOT/'src/baked-lighting.json',ROOT/'src/baked-lighting-east-solar.json',ROOT/'assets/rebuild/material-assets.json',*ROOT.glob('assets/static-bake*/static-lighting.json'),*ROOT.glob('src/apartments/*/baked*.json')]
seen={};checked=[]
def walk(v):
    if isinstance(v,str) and (v.startswith('data:image/png;base64,') or v.startswith('$png:')):
        raw=png_bytes(v) if v.startswith('$png:') else base64.b64decode(v.split(',',1)[1]);sha=hashlib.sha256(raw).hexdigest()
        if sha in seen:return
        candidate=png_transport(raw);a,b=Image.open(io.BytesIO(raw)),Image.open(io.BytesIO(candidate))
        assert a.mode==b.mode and a.size==b.size and a.tobytes()==b.tobytes()
        name='image-'+hashlib.sha256(candidate).hexdigest()[:20]+'.png'
        assert len(candidate)<=len(raw) and name in inventory and (ROOT/'docs/runtime'/name).read_bytes()==candidate
        seen[sha]=name;checked.append({'sourceSha256':sha,'resource':name,'sourceBytes':len(raw),'transportBytes':len(candidate),'pixelBytesEqual':True})
    elif isinstance(v,list):
        for x in v:walk(x)
    elif isinstance(v,dict):
        for x in v.values():walk(x)
for p in sources:walk(json.loads(p.read_text(encoding='utf-8')))
report={'result':'passed','uniquePNGs':len(checked),'sourceBytes':sum(r['sourceBytes'] for r in checked),'transportBytes':sum(r['transportBytes'] for r in checked),'checks':checked}
(ROOT/'validation/resource-png-lossless.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print({k:v for k,v in report.items() if k!='checks'})

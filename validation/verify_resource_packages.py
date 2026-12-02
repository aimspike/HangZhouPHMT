"""Verify hashed resources and unchanged canonical image / model data."""
from pathlib import Path
import base64,hashlib,json,re,subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
inventory=json.loads((ROOT/'docs/resource-inventory.json').read_text())['assets']
for name,record in inventory.items():
    body=(ROOT/'docs/runtime'/name).read_bytes()
    assert len(body)==record['bytes'] and hashlib.sha256(body).hexdigest()==record['sha256']
    assert record['sha256'].startswith(re.search(r'-([0-9a-f]{20})\.',name)[1])
    if name.endswith('.json'):
        for image in re.findall(r'\$asset:([^" ]+)',body.decode()):assert image in inventory,image
models=json.loads((ROOT/'assets/rebuild/models.json').read_text(encoding='utf-8'))
for name,entries in models['models'].items():
    for lod in ['high','mobile']:
        content=json.dumps(entries[lod],ensure_ascii=False,separators=(',',':')).encode()
        hashed=f'model-{name}-{lod}-{hashlib.sha256(content).hexdigest()[:20]}.json'
        assert (ROOT/'docs/runtime'/hashed).read_bytes()==content
for family,relative in [('a',''),('b','apartments/b/'),('c','apartments/c/')]:
    shell=(ROOT/'docs'/relative/'index.html').read_text(encoding='utf-8')
    assert len(shell.encode())<200_000
    assert 'data:image/png;base64,' not in shell
    assert shell.count("prefix='house89a.settings.v1.'")==1
    manifest=json.loads(re.search(r'await window.houseResources.start\((.*?)\);',shell)[1])
    assert manifest['family']==family
    for key in ['engine','common']:assert manifest[key] in inventory
    assert set(manifest['models'])=={'high','mobile'}
    for file in manifest['data'].values():assert file in inventory
protected=['src/plan-layout.json','src/bake-source.json','src/baked-lighting.json','src/baked-lighting-east-solar.json','src/apartments','src/interior.js','src/apartment-decor.js','src/decor-preset-a.js','assets']
if '--content-only' not in sys.argv:
    subprocess.run(['git','diff','--exit-code','HEAD','--',*protected],cwd=ROOT,check=True,stdout=subprocess.DEVNULL)
report={'result':'passed','files':len(inventory),'totalBytes':sum(v['bytes'] for v in inventory.values()),'sameAuthoredModels':len(models['models'])*2,'protectedUnchanged':protected if '--content-only' not in sys.argv else 'Separate task-specific source checks required','shells':{f:(ROOT/'docs'/p/'index.html').stat().st_size for f,p in [('a',''),('b','apartments/b'),('c','apartments/c')]}}
output='middle-decor-resource-packages.json' if '--content-only' in sys.argv else 'resource-packages.json'
(ROOT/'validation'/output).write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8',newline='\n')
print(report)

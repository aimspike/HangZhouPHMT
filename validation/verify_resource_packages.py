"""Verify hashed resources and unchanged canonical image / model data."""
from pathlib import Path
import base64,hashlib,json,re,subprocess,sys,struct,zlib
ROOT=Path(__file__).resolve().parents[1]
inventory=json.loads((ROOT/'docs/resource-inventory.json').read_text())['assets']
commons=set()
for name,record in inventory.items():
    body=(ROOT/'docs/runtime'/name).read_bytes()
    assert len(body)==record['bytes'] and hashlib.sha256(body).hexdigest()==record['sha256']
    assert record['sha256'].startswith(re.search(r'-([0-9a-f]{20})\.',name)[1])
    if name.endswith('.json'):
        for image in re.findall(r'\$asset:([^" ]+)',body.decode()):assert image in inventory,image
models=json.loads((ROOT/'assets/rebuild/models.json').read_text(encoding='utf-8'))
def packet(body):
    if body[:8]==b'PHMTZP1\0':body=zlib.decompress(body[8:])
    assert body[:8]==b'PHMTPK1\0'
    length=struct.unpack_from('<I',body,8)[0]
    return json.loads(body[12:12+length]),body[12+length:]
def model_value(value,blob):
    if isinstance(value,list):return [model_value(v,blob) for v in value]
    if isinstance(value,dict):
        if '$bytes' in value:
            offset,length=value['$bytes'];assert offset>=0 and offset+length<=len(blob)
            return base64.b64encode(blob[offset:offset+length]).decode()
        return {k:model_value(v,blob) for k,v in value.items()}
    return value
for name,entries in models['models'].items():
    for lod in ['high','mobile']:
        files=[n for n in inventory if n.startswith(f'model-{name}-{lod}-')]
        assert len(files)==1
        header,blob=packet((ROOT/'docs/runtime'/files[0]).read_bytes())
        assert header['encoding']=='model-bytes-v1' and model_value(header['value'],blob)==entries[lod]
for family,relative in [('a',''),('b','apartments/b/'),('c','apartments/c/')]:
    shell=(ROOT/'docs'/relative/'index.html').read_text(encoding='utf-8')
    assert len(shell.encode())<200_000
    assert 'data:image/png;base64,' not in shell
    assert shell.count("prefix='house89a.settings.v1.'")==1
    manifest=json.loads(re.search(r'await window.houseResources.start\((.*?)\);',shell)[1])
    assert manifest['family']==family
    assert manifest['version']==2
    commons.add(manifest['common'])
    for key in ['engine','common']:assert manifest[key] in inventory
    assert set(manifest['models'])=={'high','mobile'}
    for file in manifest['data'].values():assert file in inventory
    index=json.loads((ROOT/'docs/runtime'/manifest['imagePacks']).read_text())
    for file in set(index.values()):
        assert file in inventory
        header,blob=packet((ROOT/'docs/runtime'/file).read_bytes());assert header['encoding']=='image-pack-v1'
        for entry in header['images']:
            assert index[entry['name']]==file
            assert blob[entry['offset']:entry['offset']+entry['bytes']]==(ROOT/'docs/runtime'/entry['name']).read_bytes()
    for lod,file in manifest['furniture'].items():
        table=json.loads((ROOT/'docs/runtime'/file).read_text());assert table['encoding']=='delta-int32-v1'
        source=json.loads((ROOT/('assets/static-bake' if family=='a' else f'assets/static-bake-{family}')/'static-lighting.json').read_text())['layouts']['a']['mobileMeshes' if lod=='mobile' else 'meshes']
        for key,record in table['records'].items():
            blob=base64.b64decode(record['indices']);delta=struct.unpack('<'+'i'*(len(blob)//4),blob);values=[];n=0
            for d in delta:n+=d;values.append(n)
            original=base64.b64encode(struct.pack('<'+'I'*len(values),*values)).decode()
            assert {**record,'indices':original}==source[key]
assert len(commons)==1,'Common code must share one URL across apartments'
protected=['src/plan-layout.json','src/bake-source.json','src/baked-lighting.json','src/baked-lighting-east-solar.json','src/apartments','src/interior.js','src/apartment-decor.js','src/decor-preset-a.js','assets']
if '--content-only' not in sys.argv:
    subprocess.run(['git','diff','--exit-code','HEAD','--',*protected],cwd=ROOT,check=True,stdout=subprocess.DEVNULL)
report={'result':'passed','files':len(inventory),'totalBytes':sum(v['bytes'] for v in inventory.values()),'sameAuthoredModels':len(models['models'])*2,'protectedUnchanged':protected if '--content-only' not in sys.argv else 'Separate task-specific source checks required','shells':{f:(ROOT/'docs'/p/'index.html').stat().st_size for f,p in [('a',''),('b','apartments/b'),('c','apartments/c')]}}
output='middle-decor-resource-packages.json' if '--content-only' in sys.argv else 'resource-packages.json'
(ROOT/'validation'/output).write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8',newline='\n')
print(report)

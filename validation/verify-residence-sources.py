"""Prove the limited furniture / bake scope against the synchronized baseline."""
from pathlib import Path
import json,gzip,subprocess,hashlib,sys
ROOT=Path(__file__).resolve().parents[1]
BASE='29e9feb'
def previous(path):return subprocess.check_output(['git','show',BASE+':'+str(path).replace('\\','/')],cwd=ROOT)
def original_json(path):return json.loads(previous(path))
def load(path):return json.loads((ROOT/path).read_text(encoding='utf8'))
def same_text(path):assert (ROOT/path).read_text(encoding='utf8').replace('\r\n','\n')==previous(path).decode().replace('\r\n','\n'),path
protected=['src/plan-layout.json','src/bake-source.json','src/baked-lighting.json','src/baked-lighting-east-solar.json','src/interior.js','src/decor-preset-a.js','assets/rebuild/models.json','assets/rebuild/material-assets.json']
for family in ['b','c']:
    protected.extend(f'src/apartments/{family}/'+name for name in ['apartment.json','plan-layout.json','bake-source.json','baked-lighting.json','baked-east-solar.json','bake-manifest.json'])
for path in protected:same_text(path)
unchanged_assets={}
for folder in ['static-bake','static-bake-east','static-bake-c','static-bake-c-east']:
    count=0
    for name in subprocess.check_output(['git','ls-tree','-r','--name-only',BASE,'assets/'+folder],cwd=ROOT).decode().splitlines():
        if name.endswith('static-lighting.json') and folder.startswith('static-bake-c'):
            old=original_json(name);new=load(name);key='src/apartment-decor.js'
            assert new['inputHashes'][key]==hashlib.sha256((ROOT/key).read_text(encoding='utf8').encode()).hexdigest()
            new['inputHashes'][key]=old['inputHashes'][key];assert new==old,name
        else:assert (ROOT/name).read_bytes()==previous(name),name
        count+=1
    unchanged_assets[folder]=count
scene='assets/static-bake-b/scene.json.gz'
old=json.loads(gzip.decompress(previous(scene)));new=json.loads(gzip.decompress((ROOT/scene).read_bytes()))
assert new['layouts']['bare']==old['layouts']['bare']
def room_objects(data):
    result={}
    for obj in data['objects']:
        if not obj['isDecor']:continue
        groups=[{**g,'material':data['materials'][g['material']]} for g in obj['groups']]
        rooms={g['material']['room'] for g in groups};assert len(rooms)==1
        value={k:v for k,v in obj.items() if k not in ['id','groups']};value['groups']=groups
        result.setdefault(next(iter(rooms)),[]).append(json.dumps(value,sort_keys=True,separators=(',',':')))
    return {room:sorted(values) for room,values in result.items()}
for layout in ['a','a-mobile']:
    a,b=old['layouts'][layout],new['layouts'][layout]
    assert [o for o in a['objects'] if not o['isDecor']]==[o for o in b['objects'] if not o['isDecor']]
    aa,bb=room_objects(a),room_objects(b)
    changed=[room for room in aa if aa[room]!=bb[room]];assert changed==['dining'],(layout,changed)
for family in ['b','b-east']:
    path=f'assets/static-bake-{family}/static-lighting.json';data=load(path);assert data['layouts']['bare']==original_json(path)['layouts']['bare']
    assert data['samples']==2048 and data['furnitureSamples']==1024 and data['aoSamples']==256
    for file,expected in data['inputHashes'].items():assert hashlib.sha256((ROOT/file).read_text(encoding='utf8').encode()).hexdigest()==expected,(family,file)
    assert all(key in data for key in ['scriptSha256','authoringScriptSha256','seconds'])
catalogue=load('src/residence-catalogue.json');assert catalogue['count']==4*23*4==368
assert catalogue['residentialFloors']==[2,24]
assert {k:v['middleFamily'] for k,v in catalogue['buildings'].items()}=={'1':'c','2':'b','3':'b','4':'c'}
assert catalogue['areaSampleFloor']==18
report={'result':'passed','baseline':BASE,'protectedSourcePaths':protected,'unchangedAssets':unchanged_assets,'BArchitectureAndBareSceneExactlyUnchanged':True,'BChangedDecorRooms':['dining'],'BWestEastBareLightingPayloadsExactlyUnchanged':True,'COnlyInputSourceHashRefreshed':True,'catalogueCount':368,'areaScope':'16 floor-18 source samples; other floors explicitly show an approximate same-column reference','orientation':'provisional model registration, not a confirmed numbered geographic standard-floor plan'}
(ROOT/'validation/residence-source-scope.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print('Protected architecture, A/C bake assets, B non-dining furniture and both bare payloads passed')

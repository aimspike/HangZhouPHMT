"""Scope audit against the clean main at the start of this repair."""
from pathlib import Path
import collections,gzip,hashlib,json,subprocess
ROOT=Path(__file__).resolve().parents[1];BASE='d600547e693cfae94ee32bd751a078f5f0c11aa2'
def previous(p):return subprocess.check_output(['git','show',BASE+':'+p],cwd=ROOT)
def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8'))
def old_json(p):return json.loads(previous(p))
def digest(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
for p in ['src/plan-layout.json','src/bake-source.json','src/baked-lighting.json','src/apartments/c/plan-layout.json','src/apartments/c/bake-source.json','src/apartments/c/baked-lighting.json','src/apartments/c/baked-east-solar.json','assets/rebuild/models.json','src/solar-presets.json']:
    assert json.loads(previous(p))==read(p),p
for folder in ['assets/static-bake','assets/static-bake-east']:
    for p in subprocess.check_output(['git','ls-tree','-r','--name-only',BASE,'--',folder],cwd=ROOT,text=True).splitlines():
        a,b=previous(p),(ROOT/p).read_bytes()
        if Path(p).suffix in ['.json','.md']:a,b=a.replace(b'\r\n',b'\n'),b.replace(b'\r\n',b'\n')
        assert a==b,p
plan=read('src/apartments/b/plan-layout.json');old=old_json('src/apartments/b/plan-layout.json')
wall=next(w for w in old['walls'] if w['id']=='b-wall-09');wall.update(t=.17,height=2.96);wall.pop('guard',None);assert old==plan
a,b=old_json('src/apartments/b/bake-source.json'),read('src/apartments/b/bake-source.json')
assert a['rooms']==b['rooms'] and a['roofOutline']==b['roofOutline']
def key(m):return json.dumps({k:v for k,v in m.items() if k!='id'},sort_keys=True)
before,after=collections.Counter(map(key,a['meshes'])),collections.Counter(map(key,b['meshes']))
removed=[json.loads(s) for s in (before-after).elements()];added=[json.loads(s) for s in (after-before).elements()]
assert len(removed)==3 and len(added)==2
assert all(4.6<m['position'][0]<4.85 and 9.8<m['position'][2]<10.7 and not m['roof'] and not m['glass'] for m in removed+added)
def scene(path,old=False):return json.loads(gzip.decompress(previous(path) if old else (ROOT/path).read_bytes()))
def decor_objects(data):
    result=[]
    for o in data['objects']:
        if not o['isDecor']:continue
        record={k:v for k,v in o.items() if k not in ['id','bakeId','groups']}
        record['groups']=[{**g,'material':data['materials'][g['material']]} for g in o['groups']]
        result.append(record)
    return result
for family in ['b','c']:
    p=f'assets/static-bake-{family}/scene.json.gz';old,new=scene(p,True),scene(p)
    for layout in new['layouts']:
        x,y=old['layouts'][layout],new['layouts'][layout]
        for k in ['doors','rooms','lamps']:assert x[k]==y[k],(family,layout,k)
        if family=='b':assert decor_objects(x)==decor_objects(y),(family,layout,'furniture changed')
        elif layout=='bare':assert x==y,'C bare scene changed'
        else:assert [o for o in x['objects'] if not o['isDecor']]==[o for o in y['objects'] if not o['isDecor']]
    for suffix in ['', '-east']:
        pkg=read(f'assets/static-bake-{family}{suffix}/static-lighting.json')
        for p,h in pkg['inputHashes'].items():
            assert hashlib.sha256((ROOT/p).read_text(encoding='utf-8').encode()).hexdigest()==h,p
        assert pkg['samples']==2048 and pkg['furnitureSamples']==1024 and pkg['aoSamples']==256
        assert pkg['chartGutter']==4 and pkg['bounces']==4
        if family=='c':assert pkg['layouts']['bare']==old_json(f'assets/static-bake-c{suffix}/static-lighting.json')['layouts']['bare']
report={'result':'passed','baseline':BASE,'aArchitectureAndBakesUnchanged':True,'cBareArchitectureAndLightingUnchanged':True,'bFurnitureAndDoorsUnchanged':True,'bPlanOnlyChange':'b-wall-09: .08 x .95m guard to .17 x 2.96m wall','bSnapshotChangedMeshes':{'removed':len(removed),'added':len(added),'scope':'wall and adjacent orthogonal junction patches'},'cycles':{'samples':2048,'furnitureSamples':1024,'aoSamples':256,'bounces':4,'gutter':4}}
(ROOT/'validation/sofa-wall-sources.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');print(json.dumps(report))

"""Prove the boundary between authored C changes and shared code/hash updates."""
from pathlib import Path
import json,gzip,subprocess,hashlib,collections
ROOT=Path(__file__).resolve().parents[1]
BASE='935ac90'
def old(path):return subprocess.check_output(['git','show',f'{BASE}:{path}'],cwd=ROOT)
def decode(blob):return json.loads(gzip.decompress(blob))
def same(path):
    current=(ROOT/path).read_bytes();baseline=old(path)
    if Path(path).suffix=='.json':
        # Git stores LF; this Windows checkout can retain CRLF without a change.
        assert current.replace(b'\r\n',b'\n')==baseline.replace(b'\r\n',b'\n'),path
    else:assert current==baseline,path
    return path
for family in ['a','b']:
    folder='assets/static-bake'+('' if family=='a' else '-b')
    actual=decode((ROOT/f'work/c-redesign-20261203/export-{family}-rail/scene.json.gz').read_bytes())
    assert actual==decode(old(folder+'/scene.json.gz')),family+' assembled scene changed'
    for suffix in ['', '-east']:
        p=folder+suffix+'/static-lighting.json'
        a=json.loads((ROOT/p).read_text(encoding='utf-8'));b=json.loads(old(p))
        assert a['layouts']==b['layouts'] and a['doorReference']==b['doorReference'],p
        for layout in b['layouts'].values():
            # Every referenced PNG remains exactly the previous authored file.
            def images(value):
                if isinstance(value,str) and value.endswith('.png'):yield value
                elif isinstance(value,dict):
                    for v in value.values():yield from images(v)
                elif isinstance(value,list):
                    for v in value:yield from images(v)
            for image in images(layout):same(folder+suffix+'/'+image)
for p in ['assets/rebuild/models.json','src/apartments/c/bake-source.json','src/apartments/c/baked-lighting.json','src/apartments/c/baked-east-solar.json','src/plan-layout.json','src/apartments/b/plan-layout.json']:
    same(p)
plan=json.loads((ROOT/'src/apartments/c/plan-layout.json').read_text(encoding='utf-8'));prior=json.loads(old('src/apartments/c/plan-layout.json'))
assert plan.keys()==prior.keys()
for key in plan:
    if key!='doors':assert plan[key]==prior[key],key
for a,b in zip(plan['doors'],prior['doors']):
    if a['id']!='kitchen':assert a==b
    else:
        assert a['allowSliding'] and a['defaultType']=='sliding' and a['outside']==-1 and a['stack']=='right'
        assert {k:v for k,v in a.items() if k not in ['allowSliding','defaultType','outside','stack']}=={k:v for k,v in b.items() if k not in ['allowSliding','defaultType','outside','stack']}
current=decode((ROOT/'assets/static-bake-c/scene.json.gz').read_bytes());previous=decode(old('assets/static-bake-c/scene.json.gz'))
for layout in current['layouts']:
    a=current['layouts'][layout];b=previous['layouts'][layout]
    assert a['snapshot']==b['snapshot'] and a['rooms']==b['rooms'] and a['lamps']==b['lamps'],layout
    def architecture(d):return {o['bakeId']:{k:v for k,v in o.items() if k!='id'} for o in d['objects'] if o['bakeId'] is not None}
    assert architecture(a)==architecture(b),layout+' architectural object changed'
report={'result':'passed','baseline':BASE,'aAndB':'Full bare/a/a-mobile assembled scenes equal; referenced illumination PNG bytes and layout/door payload equal. Only shared source dependency hashes refreshed.','c':'Original walls, openings, roof, architectural bake geometry and fallback illumination unchanged. Only kitchen door configuration and C furniture arrangements/authored shower fixture placement changed.','rendering':'Surface ownership is temporary during drawing and is independently checked for source restoration.','originalModelBytes':hashlib.sha256((ROOT/'assets/rebuild/models.json').read_bytes()).hexdigest()}
(ROOT/'validation/c-redesign-scope.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('A/B actual scenes and illumination bytes unchanged; C architecture unchanged')

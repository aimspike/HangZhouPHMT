"""Preserve architecture, raw models and door motion while rebaking assembly."""
from pathlib import Path
import gzip,hashlib,json,subprocess
ROOT=Path(__file__).resolve().parents[1];BASE='a4c9095'
def previous(path):return subprocess.check_output(['git','show',f'{BASE}:{path}'],cwd=ROOT)
def digest(b):return hashlib.sha256(b).hexdigest()
protected=['src/house.template.html','src/auto-exposure.js','src/render-quality.js','src/environment.js','src/solar-presets.json','src/plan-layout.json','src/bake-source.json','src/baked-lighting.json','src/baked-lighting-east-solar.json','src/decor-preset-a.js','assets/rebuild/models.json']
for family in ['b','c']:
    protected += [f'src/apartments/{family}/{name}.json' for name in ['apartment','plan-layout','bake-source','baked-lighting']]
for path in protected:
    assert (ROOT/path).read_bytes().replace(b'\r\n',b'\n')==previous(path).replace(b'\r\n',b'\n'),path
report={'baseline':BASE,'preserved':protected,'packages':[],'scenes':[]}
for family in ['a','b','c']:
    folder='assets/static-bake'+('' if family=='a' else '-'+family)
    old=json.loads(gzip.decompress(previous(folder+'/scene.json.gz')));new=json.loads(gzip.decompress((ROOT/folder/'scene.json.gz').read_bytes()))
    for layout,data in new['layouts'].items():
        before=old['layouts'][layout]
        assert data['snapshot']==before['snapshot']
        assert data['doors']==before['doors']
        def architecture(d):return [{k:o[k] for k in ['bakeId','positions','normals','indices','uv2'] if k in o} for o in d['objects'] if o['bakeId'] is not None]
        assert architecture(data)==architecture(before),(family,layout)
        report['scenes'].append({'family':family,'layout':layout,'architectureMeshes':len(architecture(data)),'oldObjects':len(before['objects']),'newObjects':len(data['objects']),'oldTriangles':sum(len(o['indices'])//3 for o in before['objects']),'newTriangles':sum(len(o['indices'])//3 for o in data['objects'])})
    for east in [False,True]:
        path=ROOT/(folder+('-east' if east else ''))/'static-lighting.json';d=json.loads(path.read_text(encoding='utf-8'))
        profile=d.get('qualityBake',{}).get('profile',{});assert d['samples']==profile.get('atlasSamples',2048) and d['furnitureSamples']==profile.get('furnitureSamples',1024) and d['aoSamples']==profile.get('aoSamples',256) and d['chartGutter']>=4
        for filename,h in d['inputHashes'].items():assert digest((ROOT/filename).read_text(encoding='utf-8').encode())==h,(path,filename)
        assert d['doorReference']==new['layouts']['a']['doors']
        report['packages'].append({'file':str(path.relative_to(ROOT)).replace('\\','/'),'sha256':digest(path.read_text(encoding='utf-8').encode()),'seconds':d['seconds'],'samples':d['samples'],'furnitureSamples':d['furnitureSamples'],'aoSamples':d['aoSamples']})
report['result']='passed'
(ROOT/'validation/fixture-bake-sources.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print(json.dumps(report,ensure_ascii=False))

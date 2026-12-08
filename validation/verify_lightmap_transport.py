"""Invert every versioned PNG permutation and compare original channel bytes."""
from pathlib import Path
import json,re,io,hashlib
import numpy as np
from PIL import Image
ROOT=Path(__file__).resolve().parents[1];checked={};families={}
def specs(v):
    if isinstance(v,dict):
        if 'image' in v and 'file' in v:yield v
        else:
            for c in v.values():yield from specs(c)
    elif isinstance(v,list):
        for c in v:yield from specs(c)
for family,rel in [('a',''),('b','apartments/b/'),('c','apartments/c/')]:
    shell=(ROOT/'docs'/rel/'index.html').read_text(encoding='utf-8');manifest=json.loads(re.search(r'houseResources.start\((.*?)\);',shell)[1]);d=json.loads((ROOT/'docs/runtime'/manifest['data']['HOUSE_STATIC_LIGHTING']).read_text(encoding='utf-8'));canonical={}
    for east in [False,True]:
        folder=ROOT/('assets/static-bake'+('' if family=='a' else '-'+family)+('-east' if east else ''));source=json.loads((folder/'static-lighting.json').read_text(encoding='utf-8'))
        for s in specs(source):canonical[s['file']]=folder/s['file']
    count=0
    for s in specs(d):
        path=ROOT/'docs/runtime'/s['image'].removeprefix('$asset:');expected=canonical[s['file']];key=(str(path),str(expected))
        if key in checked:continue
        a=np.asarray(Image.open(path));original=np.asarray(Image.open(expected))
        if s.get('imageEncoding'):
            assert s['imageEncoding']=='rgb16-planes-v1' and s['precision']==16
            assert a.shape==(s['height']*2,s['width']//2,3)
            restored=np.empty_like(original);h=s['height'];restored[:,0::2]=a[:h];restored[:,1::2]=a[h:];a=restored
        assert a.shape==original.shape and np.array_equal(a,original),(family,s['file'])
        checked[key]={'source':s['file'],'transport':path.name,'encoding':s.get('imageEncoding','original-png'),'canonicalBytes':expected.stat().st_size,'transportBytes':path.stat().st_size};count+=1
    families[family]=count
report={'date':'2026-12-08','result':'passed','families':families,'images':len(checked),'canonicalBytes':sum(v['canonicalBytes'] for v in checked.values()),'transportBytes':sum(v['transportBytes'] for v in checked.values()),'records':list(checked.values())}
(ROOT/'validation/lightmap-transport-lossless.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8',newline='\n');print({k:v for k,v in report.items() if k!='records'})

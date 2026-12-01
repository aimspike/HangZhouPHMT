"""Audit shipped PNG gutters and exported chart mapping, after quantization."""
from pathlib import Path
import json
import numpy as np
from PIL import Image

root=Path(__file__).resolve().parents[1]
data=json.loads((root/'assets/static-bake/static-lighting.json').read_text())
size=data['atlasSize'];gutter=data['chartGutter'];assert gutter>=4
occupied=np.zeros((size,size),dtype=np.uint8)
charts=[c for group in data['charts'].values() for c in group]
for c in charts:
    x,y,w,h=c['rect'];assert min(w,h)>=2
    region=occupied[y-gutter:y+h+gutter,x-gutter:x+w+gutter]
    assert region.shape==(h+2*gutter,w+2*gutter)
    assert not region.any(),'overlapping padded charts'
    region[:]=1
checked=0
for layout in ('bare','a'):
    for basis,spec in data['layouts'][layout]['atlas'].items():
        a=np.asarray(Image.open(root/'assets/static-bake'/spec['file']))[::-1]
        if spec['precision']==16:
            a=a[:,0::2].astype(np.uint16)*256+a[:,1::2]
        for c in charts:
            x,y,w,h=c['rect'];inner=a[y:y+h,x:x+w]
            actual=a[y-gutter:y+h+gutter,x-gutter:x+w+gutter]
            expected=np.pad(inner,((gutter,gutter),(gutter,gutter),(0,0)),mode='edge')
            assert np.array_equal(actual,expected),(layout,basis,c)
            checked+=1
report={'charts':len(charts),'meshes':len(data['charts']),'gutterPixels':gutter,
        'packedOverlaps':0,'encodedGuttersChecked':checked,'result':'passed'}
(root/'validation/lightmap-charts.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)

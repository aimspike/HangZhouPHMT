"""Audit shipped PNG gutters and exported chart mapping, after quantization."""
from pathlib import Path
import json
import argparse
import numpy as np
from PIL import Image

root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--package',default='static-bake')
parser.add_argument('--report',default='lightmap-charts.json')
args=parser.parse_args()
package=root/'assets'/args.package
data=json.loads((package/'static-lighting.json').read_text(encoding='utf-8'))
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
        a=np.asarray(Image.open(package/spec['file']))[::-1]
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
(root/'validation'/args.report).write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(report)

# Delivery profiles have independent packing and gutters. Check the reduced
# mobile pixels too; a whole-atlas resize would mix unrelated chart borders.
if data.get('mobileCharts'):
    mobile_size=data['mobileAtlasSize'];occupied=np.zeros((mobile_size,mobile_size),dtype=np.uint8)
    mobile_charts=[c for group in data['mobileCharts'].values() for c in group]
    for c in mobile_charts:
        x,y,w,h=c['rect'];assert min(w,h)>=2
        region=occupied[y-gutter:y+h+gutter,x-gutter:x+w+gutter]
        assert region.shape==(h+2*gutter,w+2*gutter) and not region.any()
        region[:]=1
    mobile_checked=0
    for layout in ['bare','a']:
        for basis,spec in data['layouts'][layout]['mobileAtlas'].items():
            a=np.asarray(Image.open(package/spec['file']))[::-1]
            if spec['precision']==16:a=a[:,0::2].astype(np.uint16)*256+a[:,1::2]
            assert a.shape[:2]==(mobile_size,mobile_size)
            for c in mobile_charts:
                x,y,w,h=c['rect'];inner=a[y:y+h,x:x+w]
                assert np.array_equal(a[y-gutter:y+h+gutter,x-gutter:x+w+gutter],np.pad(inner,((gutter,gutter),(gutter,gutter),(0,0)),mode='edge')),(layout,basis,c)
                mobile_checked+=1
    report['mobile']={'atlasSize':mobile_size,'charts':len(mobile_charts),'encodedGuttersChecked':mobile_checked,'packedOverlaps':0}
    (root/'validation'/args.report).write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8',newline='\n')
    print('Mobile profile:',report['mobile'])

"""Validate current delivery profiles; compare unchanged geometry only with an explicit baseline."""
from pathlib import Path
import json,hashlib,base64,argparse
import numpy as np
from PIL import Image
ROOT=Path(__file__).resolve().parents[1];P=json.loads((ROOT/'scripts/lighting-quality-profile.json').read_text(encoding='utf-8'))
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--families',default='a,b,c')
parser.add_argument('--report',default='lighting-quality-data.json')
parser.add_argument('--baseline-root',type=Path,help='Optional checkout containing assets/ with the same furniture geometry; comparison intentionally fails after geometry changes')
args=parser.parse_args()
report={'profile':P,'packages':[],'result':'pending','baselineRoot':str(args.baseline_root.resolve()) if args.baseline_root else None,'scope':'Current package validity; same-geometry comparisons run only with --baseline-root'}
def values(folder,spec):
    a=np.asarray(Image.open(folder/spec['file']))[::-1].astype(np.float32)
    if spec['precision']==16:a=(a[:,0::2]*256+a[:,1::2])/65535
    else:a/=255
    return a if spec['range']==1 else a*a*spec['range']
def specs(v):
    if isinstance(v,dict):
        if 'image' in v and 'file' in v:yield v
        else:
            for x in v.values():yield from specs(x)
    elif isinstance(v,list):
        for x in v:yield from specs(x)
for family in args.families.split(','):
    for east in [False,True]:
        name='static-bake'+('' if family=='a' else '-'+family)+('-east' if east else '');folder=ROOT/'assets'/name;d=json.loads((folder/'static-lighting.json').read_text(encoding='utf-8'))
        assert d['qualityBake']['profile']==P and d['imageStorage']=='external-png-v1'
        for key,expected in [('atlasSize',P['atlasSize']),('mobileAtlasSize',P['mobileAtlasSize']),('samples',P['atlasSamples']),('furnitureSamples',P['furnitureSamples']),('aoSamples',P['aoSamples']),('bounces',P['diffuseBounces'])]:assert d[key]==expected,(name,key)
        baseline=None
        if args.baseline_root:
            baseline=json.loads((args.baseline_root/'assets'/name/'static-lighting.json').read_text(encoding='utf-8'))
            for key in ['meshes','mobileMeshes']:
                if not east:assert d['layouts']['a'][key]==baseline['layouts']['a'][key],(name,key,'baseline geometry differs; use a matching baseline or omit --baseline-root for current validity')
        files={};max_mean_error=0.;energy_charts=0;clipped_excluded=0
        for spec in specs(d):
            path=ROOT/spec['image'][5:];assert spec['image'].startswith('$png:') and path==folder/spec['file']
            image=Image.open(path);assert image.mode=='RGB' and image.size==(spec['width'],spec['height'])
            assert spec['precision']==(8 if spec['range']==1 else 16)
            files[spec['file']]=path.stat().st_size
        for layout in ['bare','a']:
            entry=d['layouts'][layout];assert entry['atlas'].keys()==entry['mobileAtlas'].keys()
            assert entry['reflections'].keys()==entry['mobileReflections'].keys()
            for room,bases in entry['reflections'].items():
                for basis,s in bases.items():
                    mobile=entry['mobileReflections'][room][basis]
                    assert s['precision']==mobile['precision']==16
                    assert (s['width']//2,s['height'])==(P['reflectionWidth'],P['reflectionHeight'])
                    assert (mobile['width']//2,mobile['height'])==(P['mobileReflectionWidth'],P['mobileReflectionHeight'])
            for basis,s in entry['atlas'].items():
                a=values(folder,s);b=values(folder,entry['mobileAtlas'][basis]);assert np.isfinite(a).all() and np.isfinite(b).all()
                assert a.shape==(P['atlasSize'],P['atlasSize'],3) and b.shape==(P['mobileAtlasSize'],P['mobileAtlasSize'],3)
                for key,charts in d['charts'].items():
                    targets=d['mobileCharts'][key];assert len(charts)==len(targets)
                    for c,t in zip(charts,targets):
                        assert c['source']==t['source'];x,y,w,h=c['rect'];xx,yy,ww,hh=t['rect'];high=a[y:y+h,x:x+w];low=b[yy:yy+hh,xx:xx+ww]
                        # A capped HDR sample cannot reconstruct the original
                        # pre-encoding energy; disclose those charts separately.
                        if s['range']!=1 and (high.max()>=s['range']-.001 or low.max()>=s['range']-.001):clipped_excluded+=1;continue
                        delta=float(abs(high.mean(axis=(0,1))-low.mean(axis=(0,1))).max());max_mean_error=max(max_mean_error,delta)
                        assert delta<(.008 if s['range']==1 else .0006),(name,layout,basis,key,delta)
                        energy_charts+=1
        area=sum(c['rect'][2]*c['rect'][3] for charts in d['charts'].values() for c in charts)
        entry={'name':name,'seconds':d['seconds'],'images':len(files),'pngBytes':sum(files.values()),'metadataBytes':(folder/'static-lighting.json').stat().st_size,'receiverTexels':area,'mobileEnergyCharts':energy_charts,'clippedChartsExcludedFromEnergyMetric':clipped_excluded,'maximumChartMeanLinearDifference':max_mean_error}
        if baseline is not None:
            old_area=sum(c['rect'][2]*c['rect'][3] for charts in baseline['charts'].values() for c in charts)
            entry.update({'baselineSeconds':baseline['seconds'],'baselineReceiverTexels':old_area,'receiverTexelRatio':area/old_area})
        report['packages'].append(entry)
report['result']='passed'
(ROOT/'validation'/args.report).write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8',newline='\n');print(report)

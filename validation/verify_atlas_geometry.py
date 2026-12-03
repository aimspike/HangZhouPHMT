"""Verify wall surface coverage, untouched openings, CAD parity and view keys.

Checks actual emitted SVG coordinates and re-read CAD, not just source counts.
Every coordinate-grid cell is sampled; the two mirrors are checked separately.
"""
from pathlib import Path
import json,math,re,sys,xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[1];sys.path[:0]=[str(ROOT/'scripts'),str(ROOT/'work/atlas-professional/python-packages')]
import ezdxf
from atlas_wall_geometry import wall_rectangles
from atlas_opening_plates import opening_records
LIB=ROOT/'references/phmt/current-atlas-20261202'

def inside(point,rings):
    x,y=point;odd=False
    for ring in rings:
        for a,b in zip(ring,ring[1:]+ring[:1]):
            if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]:odd=not odd
    return odd

def svg_rings(element,inverse):
    rings=[]
    for path in element.attrib['d'].split('Z'):
        nums=list(map(float,re.findall(r'-?\d+(?:\.\d+)?',path)))
        if nums:rings.append([inverse(nums[i],nums[i+1]) for i in range(0,len(nums),2)])
    return rings

def run():
    data=json.loads((LIB/'manifest.json').read_text(encoding='utf8'));report={'date':'2026-12-03','result':'running','plans':[],'site':{}}
    for p in data['plans']:
        c=p['config'];ww,hh=c['width'],c['depth'];ox,oz=c['offset'];scale=min(820/ww,610/hh);left=600-ww*scale/2;top=540-hh*scale/2
        rects=wall_rectangles(p['layout']);xs=sorted({r['box'][k] for r in rects for k in [0,2]});ys=sorted({r['box'][k] for r in rects for k in [1,3]})
        checks=0
        for mirror in [False,True]:
            code=p['id']+('-E' if mirror else '-W');svg=ET.parse(LIB/'drawings'/f'{code}.svg').getroot();cad=ezdxf.readfile(LIB/'cad'/f'{code}.dxf');assert not cad.audit().errors
            def svg_inverse(x,y):return ox+(ww-(x-left)/scale if mirror else (x-left)/scale),oz+(y-top)/scale
            def cad_inverse(x,y):return ox+(ww-x/1000 if mirror else x/1000),oz-y/1000
            for kind,guard in [('wall',False),('guard',True)]:
                svgr=svg_rings(svg.find(f'.//*[@data-wall-union="{kind}"]'),svg_inverse)
                cadr=[[cad_inverse(x,y) for x,y in e.get_points('xy')] for e in cad.modelspace().query('LWPOLYLINE') if e.dxf.layer==('OPEN_PLATFORM' if guard else 'WALL')]
                assert len(svgr)==len(cadr),(code,kind,'CAD ring count')
                for ring in svgr+cadr:
                    assert len(ring)>=4
                    for a,b in zip(ring,ring[1:]+ring[:1]):assert abs(a[0]-b[0])<2e-6 or abs(a[1]-b[1])<2e-6
                for x0,x1 in zip(xs,xs[1:]):
                    for y0,y1 in zip(ys,ys[1:]):
                        x,y=(x0+x1)/2,(y0+y1)/2
                        expected=any(r['guard']==guard and r['box'][0]<x<r['box'][2] and r['box'][1]<y<r['box'][3] for r in rects)
                        assert inside((x,y),svgr)==expected,(code,kind,'SVG coverage',x,y)
                        assert inside((x,y),cadr)==expected,(code,kind,'CAD coverage',x,y)
                        checks+=2
            fills=[r for r in rects if 'junction' in r]
            assert len(svg.findall('.//*[@data-junction]'))==len(fills)
        # No added corner rectangle may enter the interior centreline of any
        # existing opening. Endpoints intentionally belong to the jambs.
        for w in p['layout']['walls']:
            length=math.dist(w['a'],w['b']);dx=(w['b'][0]-w['a'][0])/length;dy=(w['b'][1]-w['a'][1])/length
            for o in w.get('openings',[]):
                for i in range(1,40):
                    u=o['a']+(o['b']-o['a'])*i/40;x=w['a'][0]+u*dx;y=w['a'][1]+u*dy
                    assert not any(r['box'][0]+1e-6<x<r['box'][2]-1e-6 and r['box'][1]+1e-6<y<r['box'][3]-1e-6 for r in fills),(p['id'],w['id'],'fill enters opening')
        elevation=ET.parse(LIB/'drawings'/f'{p["id"]}-ELEV.svg').getroot();records=opening_records(ROOT,p);actual={r.attrib['data-opening-id']:r for r in elevation.findall('.//*[@data-opening-id]')}
        assert set(actual)=={r['id'] for r in records}
        assert {r.attrib['data-key-for'] for r in elevation.findall('.//*[@data-key-for]')}==set(actual)
        assert {r.attrib['data-plan-opening'] for r in elevation.findall('.//*[@data-plan-opening]')}==set(actual)
        for r in records:
            e=actual[r['id']];assert abs(float(e.attrib['data-width-m'])-r['width'])<1e-6 and e.attrib['data-side']==r['side']
        report['plans'].append(dict(id=p['id'],junctionPatches=len(fills),sourceOpenings=sum(len(w.get('openings',[])) for w in p['layout']['walls']),svgAndCadCellAssertions=checks,mirrors=2,indexedOpenings=len(records),fillsDoNotEnterOpenings=True))
    s=data['site'];assert s['traceBasis']['revision']==3
    assert s['parking']['count']==15 and s['parking']['visitors']==9
    assert len(s['entries'])==3 and {e['id'] for e in s['entries']}=={'EN','EE','ES'}
    assert len(s['facilities'])==8 and '文化' in s['facilities'][5]['name']
    assert len(s['roadEdges'])==8 and len(s['ramps'])==2
    for f in s['facilities']:
        if f['type']!='building':continue
        x,y,w,h=f['box']
        for b in s['buildings']:
            for sx,sy,sw,sh,_ in b['stairs']:
                assert min(x+w,sx+sw)-max(x,sx)<=1e-6 or min(y+h,sy+sh)-max(y,sy)<=1e-6,(f['id'],b['id'],'facility obscures outdoor stair')
    for code in ['S01','S02','S03']:
        svg=ET.parse(LIB/'drawings'/f'{code}.svg').getroot()
        assert {b.attrib['data-building']:b.attrib['data-engineering-id'] for b in svg.findall('.//*[@data-building]')}=={'1':'4','2':'3','3':'2','4':'1'}
        assert len(svg.findall('.//*[@data-source-stair]'))==5
        assert len(svg.findall('.//*[@data-source-feature]'))==12
        if code!='S03':
            assert len(svg.findall('.//*[@data-traced-road-edge]'))==8 and len(svg.findall('.//*[@data-source-fire]'))==4 and len(svg.findall('.//*[@data-source-entry]'))==3
    report['site']={'source':'G01 public redacted p1','transcriptionRevision':3,'individualTowerContours':4,'lowPodiumPolygons':12,'outdoorStairGroups':5,'tracedRoadEdges':8,'firePlatforms':4,'ramps':2,'groundParking':15,'sourceIndicatedEntries':3,'facilities':8,'manualVisualSourceReviewRequired':True,'surveyAccuracyClaimed':False}
    report['result']='passed';(ROOT/'validation/atlas-geometry-local.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8');print(json.dumps(report))
if __name__=='__main__':run()

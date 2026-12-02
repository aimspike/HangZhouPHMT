"""Derive B/C host envelopes from the same metric plans as the live apartment.

The four-home composition follows the whole-floor sketch and paired elevations.
It is a model registration, not a verified building/door-number assignment.
"""
from pathlib import Path
import hashlib,json

ROOT=Path(__file__).resolve().parents[1]

def inside(p,polygon):
    x,z=p;result=False
    for a,b in zip(polygon,polygon[1:]+polygon[:1]):
        if (a[1]>z)!=(b[1]>z) and x<(b[0]-a[0])*(z-a[1])/(b[1]-a[1])+a[0]:result=not result
    return result

def exposed_spans(a,b,others):
    """Keep only edge intervals without an adjoining slab across the edge."""
    axis=0 if a[1]==b[1] else 1;other=1-axis;lo,hi=sorted([a[axis],b[axis]])
    cuts=sorted({round(lo,6),round(hi,6)}|{round(p[axis],6) for poly in others for p in poly if lo<p[axis]<hi})
    result=[]
    for low,high in zip(cuts,cuts[1:]):
        p=a.copy();p[axis]=(low+high)/2
        probes=[]
        for sign in [-1,1]:
            q=p.copy();q[other]+=.01*sign;probes.append(q)
        if not any(inside(q,poly) for poly in others for q in probes):
            # A neighbour's unrelated corner need not split an exposed pane.
            # Merge contiguous exposed intervals before clipping openings.
            if result and abs(result[-1][1]-(low-lo))<1e-6:result[-1][1]=high-lo
            else:result.append([low-lo,high-lo])
    return result

def union_outline(polygons):
    xs=sorted({p[0] for poly in polygons for p in poly});zs=sorted({p[1] for poly in polygons for p in poly});edges={}
    for x,xx in zip(xs,xs[1:]):
        for z,zz in zip(zs,zs[1:]):
            if not any(inside(((x+xx)/2,(z+zz)/2),poly) for poly in polygons):continue
            corners=[(x,z),(xx,z),(xx,zz),(x,zz)]
            for a,b in zip(corners,corners[1:]+corners[:1]):
                if (b,a) in edges:del edges[b,a]
                else:edges[a,b]=True
    links={a:b for a,b in edges};loops=[]
    while links:
        first=min(links);loop=[first];v=links.pop(first)
        while v!=first:loop.append(v);v=links.pop(v)
        loops.append([list(b) for a,b,c in zip(loop[-1:]+loop[:-1],loop,loop[1:]+loop[:1]) if not(a[0]==b[0]==c[0] or a[1]==b[1]==c[1])])
    # No courtyard cap is invented; individual unit slabs are rendered instead.
    return max(loops,key=lambda poly:abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(poly,poly[1:]+poly[:1]))))

def profile(family):
    folder=ROOT/f'src/apartments/{family}'
    config=json.loads((folder/'apartment.json').read_text(encoding='utf-8'))
    layout=json.loads((folder/'plan-layout.json').read_text(encoding='utf-8'))
    a=json.loads((ROOT/'src/plan-layout.json').read_text(encoding='utf-8'))
    width,depth=config['width'],config['depth'];ox,oz=config['offset'];total=12.4+2*width
    a_slab=[[1.7,0],[6.2,0],[6.2,12.5],[0,12.5],[0,2.9],[1.7,2.9]]
    # All selected-unit coordinates stay canonical. Only its world placement is
    # changed, so no wall/door/bake geometry is touched by this correction.
    kits={}
    for name,plan,slab,offset,w in [('a',a,a_slab,[0,0],6.2),(family,layout,config['slab'],[ox,oz],width)]:
        ids={'b':{'b-wall-00','b-wall-01','b-wall-02','b-wall-03','b-wall-04','b-wall-05','b-wall-06','b-wall-07','b-wall-09','b-wall-10','b-wall-11','b-wall-12','b-wall-15','b-wall-21','b-wall-22','b-wall-23'},'c':{'c-wall-00','c-wall-01','c-wall-02','c-wall-03','c-wall-04','c-wall-05','c-wall-06','c-wall-07','c-wall-09','c-wall-13','c-wall-14','c-wall-15','c-wall-16','c-wall-17'}}
        walls=[]
        for wall in plan['walls']:
            if name!='a' and wall['id'] not in ids[name]:continue
            if name=='a':
                # A's north/side/south external walls include recessed platform
                # and balcony windows; the centre partitions are not a facade.
                if wall['id'] not in ['north-platform','kitchen-north','platform-west','study-west','east','balcony-east-post','balcony-east','living-north','west','south-platform-west','south-guard','study-north','platform-divider','master-south','balcony-door']:continue
            v=json.loads(json.dumps(wall));v['a']=[round(v['a'][0]-offset[0],6),round(v['a'][1]-offset[1],6)];v['b']=[round(v['b'][0]-offset[0],6),round(v['b'][1]-offset[1],6)];walls.append(v)
        kits[name]={'width':w,'slab':[[round(x-offset[0],6),round(z-offset[1],6)] for x,z in slab],'walls':walls}
    units=[{'id':'a-west','family':'a','origin':[0,0],'mirror':False},
           {'id':'middle-west','family':family,'origin':[6.2,round(12.5-depth,6)],'mirror':False},
           {'id':'middle-east','family':family,'origin':[round(6.2+width,6),round(12.5-depth,6)],'mirror':True},
           {'id':'a-east','family':'a','origin':[round(6.2+2*width,6),0],'mirror':True}]
    def transform(unit,p):
        kit=kits[unit['family']];return [round(unit['origin'][0]+(kit['width']-p[0] if unit['mirror'] else p[0]),6),round(unit['origin'][1]+p[1],6)]
    polygons=[[transform(u,p) for p in kits[u['family']]['slab']] for u in units]
    for index,unit in enumerate(units):
        kit=kits[unit['family']];unit['sideExposures']={}
        for wall in kit['walls']:
            if wall['a'][0]!=wall['b'][0] or wall['a'][0] not in [0,kit['width']]:continue
            a0,b0=transform(unit,wall['a']),transform(unit,wall['b'])
            unit['sideExposures'][wall['id']]=exposed_spans(a0,b0,[p for i,p in enumerate(polygons) if i!=index])
    # Public core dimensions remain schematic, separated from the metric flats.
    north=round(12.5-depth-1.5,6)
    core=[[total/2-3.9,-3.4],[total/2+3.9,-3.4],[total/2+3.9,12.5-depth],[total/2-3.9,12.5-depth]]
    # Partition the common slab into adjacent rectangles. Overlapping core /
    # corridor polygons used as faces would fight for depth on every storey.
    common=[core,[[6.2,north],[total/2-3.9,north],[total/2-3.9,12.5-depth],[6.2,12.5-depth]],
                 [[total/2+3.9,north],[total-6.2,north],[total-6.2,12.5-depth],[total/2+3.9,12.5-depth]]]
    common=[[[round(x,6),round(z,6)] for x,z in poly] for poly in common]
    common_outline=union_outline(common)
    common_walls=[]
    # Split at all unit corners before removing faces shared with apartments.
    for a0,b0 in zip(common_outline,common_outline[1:]+common_outline[:1]):
        axis=0 if a0[1]==b0[1] else 1;lo,hi=sorted([a0[axis],b0[axis]])
        cuts=sorted({lo,hi}|{p[axis] for poly in polygons for p in poly if lo<p[axis]<hi})
        for lo,hi in zip(cuts,cuts[1:]):
            mid=a0.copy();mid[axis]=(lo+hi)/2
            if any(inside([mid[0]+dx,mid[1]+dz],poly) for poly in polygons for dx,dz in [(0,.01),(0,-.01),(.01,0),(-.01,0)]):continue
            aa=a0.copy();bb=a0.copy();aa[axis]=lo;bb[axis]=hi
            common_walls.append({'a':aa,'b':bb,'t':.17})
    polygons.extend(common);outline=union_outline(polygons)
    slab_edges=[]
    for i,polygon in enumerate(polygons):
        for a0,b0 in zip(polygon,polygon[1:]+polygon[:1]):
            axis=0 if a0[1]==b0[1] else 1;start=min(a0[axis],b0[axis])
            for low,high in exposed_spans(a0,b0,[p for j,p in enumerate(polygons) if j!=i]):
                aa=a0.copy();bb=a0.copy();aa[axis]=start+low;bb[axis]=start+high
                slab_edges.append({'a':aa,'b':bb,'owner':units[i]['id'] if i<len(units) else 'common'})
    sources=['src/plan-layout.json',f'src/apartments/{family}/plan-layout.json',f'src/apartments/{family}/apartment.json','references/whole-building-reference.png','references/phmt/window-change-2025/files/W01-facade-window-optimization-20250825.pdf']
    return {'version':1,'family':family,'width':round(total,6),'depth':15.9,'centre':[round(total/2,6),4.55],
            'activeUnit':'middle-west','activeCentre':[round(6.2+width/2,6),round(12.5-depth/2,6)],'southLine':12.5,
            'units':units,'kits':kits,'footprint':outline,'common':common,'commonWalls':common_walls,'slabEdges':slab_edges,
            'sourceHashes':{s:hashlib.sha256((ROOT/s).read_bytes()).hexdigest() for s in sources},
            'sourcePages':{'b':9,'c':10},'placementConfirmed':False,
            'basis':'W01 metric B/C plan and paired south elevations; whole-floor sketch for four-home order. Common core and neighbouring A registration remain schematic; no door numbers or family/building mapping asserted.'}

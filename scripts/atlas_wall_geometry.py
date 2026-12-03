"""Orthogonal wall union for atlas SVG and CAD, without changing model sources.

Merge rectangular solid intervals and the project's existing corner infills.
The boundary is traced from an exact coordinate grid; no buffer/round cap can
silently narrow a door or window opening.
"""
import math,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'src'))
from wall_junctions import junction_fills

def wall_rectangles(layout):
    result=[]
    for w in layout['walls']:
        dx=w['b'][0]-w['a'][0];dz=w['b'][1]-w['a'][1];length=math.hypot(dx,dz);cursor=0
        for o in sorted(w.get('openings',[]),key=lambda o:o['a'])+[{'a':length,'b':length}]:
            if o['a']>cursor:
                a=[w['a'][0]+dx/length*cursor,w['a'][1]+dz/length*cursor];b=[w['a'][0]+dx/length*o['a'],w['a'][1]+dz/length*o['a']];t=w['t']/2
                box=[min(a[0],b[0])-(t if dz else 0),min(a[1],b[1])-(t if dx else 0),max(a[0],b[0])+(t if dz else 0),max(a[1],b[1])+(t if dx else 0)]
                result.append(dict(box=[round(v,6) for v in box],guard=bool(w.get('guard')),wall=w['id']))
            cursor=o['b']
    for i,f in enumerate(junction_fills(layout)):
        if f['lo']<1.2 and f['hi']>0:
            result.append(dict(box=[*f['min'],*f['max']],guard=f['guard'],junction=i,walls=f['walls']))
    return result

def union_loops(rectangles):
    """Return closed polygon loops, including inner boundaries, in source metres."""
    if not rectangles:return []
    xs=sorted({r[k] for r in rectangles for k in [0,2]});zs=sorted({r[k] for r in rectangles for k in [1,3]})
    occupied=set()
    for i,(x0,x1) in enumerate(zip(xs,xs[1:])):
        for j,(z0,z1) in enumerate(zip(zs,zs[1:])):
            x,z=(x0+x1)/2,(z0+z1)/2
            if any(a-1e-8<x<c+1e-8 and b-1e-8<z<d+1e-8 for a,b,c,d in rectangles):occupied.add((i,j))
    edges=set()
    for i,j in occupied:
        a,b,c,d=(i,j),(i+1,j),(i+1,j+1),(i,j+1)
        for u,v,n in [(a,b,(i,j-1)),(b,c,(i+1,j)),(c,d,(i,j+1)),(d,a,(i-1,j))]:
            if n not in occupied:edges.add((u,v))
    loops=[]
    while edges:
        a,b=min(edges);edges.remove((a,b));pts=[a,b]
        while b!=a:
            candidates=[v for u,v in edges if u==b]
            assert candidates,('Unclosed wall boundary',b)
            # Right turn first at a point contact keeps each ring independent.
            prev=pts[-2];dx,dz=b[0]-prev[0],b[1]-prev[1]
            def order(v):
                vx,vz=v[0]-b[0],v[1]-b[1];cross=dx*vz-dz*vx;dot=dx*vx+dz*vz
                return 0 if cross>0 else 1 if dot>0 else 2 if cross<0 else 3
            c=min(candidates,key=order);edges.remove((b,c));pts.append(c);b=c
        pts=pts[:-1];simple=[]
        for n,b in enumerate(pts):
            a,c=pts[n-1],pts[(n+1)%len(pts)]
            if (b[0]-a[0])*(c[1]-b[1])!=(b[1]-a[1])*(c[0]-b[0]):simple.append((xs[b[0]],zs[b[1]]))
        loops.append(simple)
    return loops

def wall_regions(layout):
    rects=wall_rectangles(layout)
    return {kind:union_loops([r['box'] for r in rects if r['guard']==guard]) for kind,guard in [('wall',False),('guard',True)]}

"""Source / registration checks independent of browser diagnostics."""
from pathlib import Path
import hashlib,json,subprocess,sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from building_envelope import profile,inside

results=[]
for family in ['b','c']:
    data=profile(family)
    config=json.loads((ROOT/f'src/apartments/{family}/apartment.json').read_text(encoding='utf-8'))
    layout=json.loads((ROOT/f'src/apartments/{family}/plan-layout.json').read_text(encoding='utf-8'))
    unit=next(u for u in data['units'] if u['id']==data['activeUnit'])
    kit=data['kits'][family]
    assert data['width']==12.4+2*config['width']
    assert abs(unit['origin'][1]+config['depth']-data['southLine'])<1e-9
    # Placement reduces to the same x-3.1 / z-6.25 mapping as the baked root.
    for x,z in config['slab']:
        local=[x-config['offset'][0],z-config['offset'][1]]
        world=[unit['origin'][i]+local[i]-data['activeCentre'][i] for i in range(2)]
        assert max(abs(world[0]-(x-3.1)),abs(world[1]-(z-6.25)))<1e-9
    # Every exterior source window is present, with its original geometry.
    openings=[]
    for w in kit['walls']:
        source=next(s for s in layout['walls'] if s['id']==w['id'])
        assert w.get('openings',[])==source.get('openings',[])
        openings.extend(o.get('sourceId',o.get('id')) for o in w.get('openings',[]) if o['kind'] in ['window','sliding'])
    assert len(openings)==(7 if family=='b' else 5)
    assert data['units'][0]['sideExposures']['east'], 'A north-side return must remain exposed'
    assert data['units'][1]['sideExposures'][family+'-wall-'+('10' if family=='b' else '05')]==[], 'Shared A/middle wall must not be duplicated'
    # Check no common slab overlaps a unit, another common slab, or a mirror.
    polygons=[]
    for u in data['units']:
        k=data['kits'][u['family']]
        polygons.append([[u['origin'][0]+(k['width']-x if u['mirror'] else x),u['origin'][1]+z] for x,z in k['slab']])
    polygons+=data['common']
    xs=sorted({round(p[0],6) for poly in polygons for p in poly});zs=sorted({round(p[1],6) for poly in polygons for p in poly})
    cells=0
    for x,xx in zip(xs,xs[1:]):
        for z,zz in zip(zs,zs[1:]):
            coverage=sum(inside(((x+xx)/2,(z+zz)/2),poly) for poly in polygons)
            assert coverage<=1,(family,x,z,coverage)
            cells+=1
    results.append({'family':family,'width':data['width'],'apartmentDimensions':[config['width'],config['depth']],'activeCentre':data['activeCentre'],'openings':openings,'nonoverlappingSlabCells':cells,'sourceHashes':data['sourceHashes']})

# Environment changes must not silently replace an existing interior bake.
protected=['src/bake-source.json','src/baked-lighting.json','src/baked-east-solar.json','src/plan-layout.json','src/apartments/b','src/apartments/c','src/interior.js','src/apartment-decor.js','assets/static-bake','assets/static-bake-east','assets/static-bake-b','assets/static-bake-b-east','assets/static-bake-c','assets/static-bake-c-east','assets/rebuild']
subprocess.run(['git','diff','--exit-code','HEAD','--',*protected],cwd=ROOT,check=True,stdout=subprocess.DEVNULL)
report={'result':'passed','basis':'W01 pages 9 / 10 dimensions and openings, whole-floor sketch order. Core and building-family allocation are schematic.','families':results,'protectedInteriorPathsUnchanged':protected}
(ROOT/'validation/middle-envelope-sources.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Source coordinates, 12 openings, non-overlapping slabs and unchanged interior assets passed')

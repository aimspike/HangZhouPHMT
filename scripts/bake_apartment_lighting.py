"""Run the existing architectural lamp/solar/sky bake per apartment package."""
from pathlib import Path
import sys,json,hashlib,types
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'src'))
family=sys.argv[1];assert family in ['b','c'];folder=ROOT/f'src/apartments/{family}';work=ROOT/f'work/apartment-bake-{family}';work.mkdir(exist_ok=True);(work/'validation').mkdir(exist_ok=True)
def code(name):
    s=(ROOT/'src'/name).read_text(encoding='utf-8')
    s=s.replace("ROOT=Path(__file__).parent",f"ROOT=Path({str(folder)!r})")
    s=s.replace("(ROOT/'solar-presets.json')",f"(Path({str(ROOT/'src/solar-presets.json')!r}))")
    s=s.replace("ROOT.parent/'validation/",f"Path({str(work/'validation')!r})/'")
    return s
def finalize():
    data=json.loads((work/'canonical/baked-lighting.json').read_text(encoding='utf-8'))
    base=json.loads((folder/'baked-lighting.json').read_text(encoding='utf-8'))
    assert [(m['id'],m['width'],m['height'],m.get('rects')) for m in data['maps']]==[(m['id'],m['width'],m['height'],m.get('rects')) for m in base['maps']]
    assert data['solarSite']['presets'][0]['direction'][0]==-base['solarSite']['presets'][0]['direction'][0]
    output={'side':'east','worldSunUnchanged':True,'maps':[{k:m[k] for k in ['id','sunImage','sunBounceImage']} for m in data['maps']]}
    (folder/'baked-east-solar.json').write_text(json.dumps(output,separators=(',',':'))+'\n',encoding='utf-8')
    paths=[f'src/apartments/{family}/{f}' for f in ['apartment.json','plan-layout.json','bake-source.json','baked-lighting.json','baked-east-solar.json']]+['scripts/bake_apartment_lighting.py','src/bake_lighting.py','src/solar_bake.py','src/sky_bake.py','src/daylight_transport.py','src/roof_geometry.py','src/solar-presets.json']
    (folder/'bake-manifest.json').write_text(json.dumps({'family':family,'hashes':{p:hashlib.sha256((ROOT/p).read_text(encoding='utf-8').encode()).hexdigest() for p in paths}},indent=2)+'\n',encoding='utf-8')
if '--finalize' in sys.argv:
    finalize();sys.exit(0)
resume='--mirror-only' in sys.argv
if not resume:exec(compile(code('bake_lighting.py'),'bake_lighting.py','exec'),{'__file__':str(ROOT/'src/bake_lighting.py'),'Path':Path})
module=types.ModuleType('daylight_transport');source=code('daylight_transport.py')
source=source.replace("if r['id']=='living':r.update(w=6.2)","if r['id']=='living':\n        connected=[q for q in source['rooms'] if q['id'] in ['living','dining']]\n        x=min(q['x'] for q in connected);z=min(q['z'] for q in connected)\n        r.update(x=x,z=z,w=max(q['x']+q['w'] for q in connected)-x,d=max(q['z']+q['d'] for q in connected)-z)")
exec(compile(source,'daylight_transport.py','exec'),module.__dict__);sys.modules['daylight_transport']=module
if not resume:
    for name in ['solar_bake.py','sky_bake.py']:exec(compile(code(name),name,'exec'),{'__file__':str(ROOT/'src'/name),'Path':Path})
# Mirrored solar data uses the same canonical charts with the world sun intact.
for preset in module.site['presets']:preset['direction'][0]*=-1
mirror=work/'canonical';mirror.mkdir(exist_ok=True);(work/'validation').mkdir(exist_ok=True);module.ROOT=mirror
exec(compile(code('solar_bake.py'),'solar_bake.py','exec'),{'__file__':str(ROOT/'src/solar_bake.py'),'Path':Path})
finalize()

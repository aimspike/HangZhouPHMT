"""Run the existing solar/sky pipeline in an isolated mirrored canonical frame."""
from pathlib import Path
import sys,runpy,json,hashlib
root=Path(__file__).resolve().parents[1];sys.path.insert(0,str(root/'src'))
import daylight_transport as transport
for preset in transport.site['presets']:preset['direction'][0]*=-1
work=root/'work/east-apartment';(work/'canonical').mkdir(parents=True,exist_ok=True);(work/'validation').mkdir(exist_ok=True)
transport.ROOT=work/'canonical'
runpy.run_path(str(root/'src/bake_sun.py'),run_name='__main__')
data=json.loads((work/'canonical/baked-lighting.json').read_text(encoding='utf-8'))
output={'side':'east','worldSunUnchanged':True,'solarSite':data['solarSite'],'solarBake':data['solarBake'],'maps':[{k:m[k] for k in ['id','sunImage','sunBounceImage']} for m in data['maps']],
        'sourceHashes':{p:hashlib.sha256((root/p).read_text(encoding='utf-8').encode()).hexdigest() for p in ['src/bake-source.json','src/baked-lighting.json','src/solar-presets.json','src/solar_bake.py','src/sky_bake.py','src/daylight_transport.py','scripts/bake_east_sun.py']}}
(root/'src/baked-lighting-east-solar.json').write_text(json.dumps(output,separators=(',',':'))+'\n',encoding='utf-8')

"""Cycles packages for the separately exported B/C scenes (including mirrors)."""
from pathlib import Path
import os,json,hashlib,sys
ROOT=Path(__file__).resolve().parents[1];family=os.environ['APARTMENT_FAMILY'];assert family in ['b','c'];east=os.environ.get('APARTMENT_EAST')=='1'
base=ROOT/'scripts/bake_static_cycles.py';out=ROOT/('assets/static-bake-'+family+('-east' if east else ''))
out.mkdir(exist_ok=True);source=base.read_text(encoding='utf-8')
previous_bare=None
if os.environ.get('APARTMENT_DECOR_ONLY')=='1':
    previous_bare=json.loads((out/'static-lighting.json').read_text())['layouts']['bare']
    source=source.replace("for layout in ['bare','a','a-mobile']:","for layout in ['a','a-mobile']:")
source=source.replace("OUT=ROOT/'assets/static-bake';WORK=ROOT/'work/static-bake'",f"OUT=Path({str(out)!r});WORK=ROOT/'work/static-bake-{family}{'-east' if east else ''}'")
if east:source=source.replace("(OUT/'scene.json.gz')",f"(ROOT/'assets/static-bake-{family}/scene.json.gz')")
source=source.replace("ROOT/'src/baked-lighting.json'",f"ROOT/'src/apartments/{family}/baked-lighting.json'")
source=source.replace("'src/plan-layout.json'",f"'src/apartments/{family}/plan-layout.json'").replace("'src/bake-source.json'",f"'src/apartments/{family}/bake-source.json'").replace("'src/decor-preset-a.js'","'src/apartment-decor.js'")
# Floor receiver filtering uses exported room membership, never A's 14 indices.
source=source.replace("o['bakeId']<14",f"o['bakeId']<len(SOURCE['layouts'][layout]['rooms'])")
if east:
    source=source.replace("SIZE=int(os.environ", "for p in SITE['presets']:p['direction'][0]*=-1\nSIZE=int(os.environ",1)
    source=source.replace("['sky','morning','noon','dusk','lamps','ao']","['morning','noon','dusk']").replace("['sky','morning','noon','dusk','lamps']","['morning','noon','dusk']")
source=source.replace("def encode_png(name,array,ao=False,precision=8):",f"def encode_png(name,array,ao=False,precision=8):\n    name='{family}{'-east' if east else ''}-'+name")
exec(compile(source,str(base),'exec'),{'__file__':str(base),'__name__':'__main__'})
data=json.loads((out/'static-lighting.json').read_text());data['authoringScriptSha256']=hashlib.sha256(Path(__file__).read_text(encoding='utf-8').encode()).hexdigest()
if previous_bare is not None:data['layouts']['bare']=previous_bare
for path in [f'src/apartments/{family}/apartment.json','src/apartment-decor.js','scripts/bake_apartment_cycles.py']:
    data['inputHashes'][path]=hashlib.sha256((ROOT/path).read_text(encoding='utf-8').encode()).hexdigest()
(out/'static-lighting.json').write_text(json.dumps(data,separators=(',',':'))+'\n')

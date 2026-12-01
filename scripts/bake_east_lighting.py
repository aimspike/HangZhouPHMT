"""Bake the mirrored apartment with unchanged world sun directions.

In the west canonical frame the east apartment sees (-sun.x, sun.y, sun.z).
Sky/lamp/AO transport is invariant under this mirror and remains shared.
Run in Blender; never changes or overwrites the west package.
"""
from pathlib import Path
import hashlib,json

root=Path(__file__).resolve().parents[1]
base=root/'scripts/bake_static_cycles.py'
out=root/'assets/static-bake-east';out.mkdir(exist_ok=True)
source=base.read_text(encoding='utf-8')
source=source.replace("OUT=ROOT/'assets/static-bake';WORK=ROOT/'work/static-bake'", "OUT=ROOT/'assets/static-bake-east';WORK=ROOT/'work/static-bake-east'")
source=source.replace("(OUT/'scene.json.gz')", "(ROOT/'assets/static-bake/scene.json.gz')")
source=source.replace("SIZE=int(os.environ", "for p in SITE['presets']:p['direction'][0]*=-1\nSIZE=int(os.environ",1)
source=source.replace("['sky','morning','noon','dusk','lamps','ao']", "['morning','noon','dusk']")
source=source.replace("['sky','morning','noon','dusk','lamps']", "['morning','noon','dusk']")
source=source.replace("def encode_png(name,array,ao=False,precision=8):", "def encode_png(name,array,ao=False,precision=8):\n    name='east-'+name")
exec(compile(source,str(base),'exec'),{'__file__':str(base),'__name__':'__main__'})
data=json.loads((out/'static-lighting.json').read_text())
data['mirrorOf']='west canonical coordinates; world sun unchanged'
data['authoringScriptSha256']=hashlib.sha256(Path(__file__).read_bytes().replace(b'\r\n',b'\n')).hexdigest()
data['baseScriptSha256']=hashlib.sha256(base.read_text(encoding='utf-8').encode()).hexdigest()
data['sharedWestPackageSha256']=hashlib.sha256((root/'assets/static-bake/static-lighting.json').read_text(encoding='utf-8').encode()).hexdigest()
(out/'static-lighting.json').write_text(json.dumps(data,separators=(',',':'))+'\n',encoding='utf-8')

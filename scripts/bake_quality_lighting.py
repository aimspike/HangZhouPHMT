"""Higher quality Cycles bases, with independent desktop/mobile delivery.

Run in Blender with QUALITY_FAMILY=a|b|c and QUALITY_EAST=0|1.
Canonical assets stay intact until measured comparisons approve the result.
The v1 baker remains a reproducible baseline, not silently reconfigured.
"""
from pathlib import Path
import os,json,hashlib,sys
ROOT=Path(__file__).resolve().parents[1];family=os.environ.get('QUALITY_FAMILY','a');east=os.environ.get('QUALITY_EAST')=='1';assert family in ['a','b','c']
PROFILE=ROOT/'scripts/lighting-quality-profile.json';P=json.loads(PROFILE.read_text(encoding='utf-8'))
name=family+('-east' if east else '');OUT=ROOT/'work/lighting-quality-20261203/bake'/name;OUT.mkdir(parents=True,exist_ok=True)
base=ROOT/'scripts/bake_static_cycles.py';source=base.read_text(encoding='utf-8')
def replace(old,new):
    global source
    if old not in source:raise RuntimeError('Base baker contract changed: '+old[:100])
    source=source.replace(old,new)
def h(path):return hashlib.sha256(path.read_text(encoding='utf-8').encode()).hexdigest()
canonical=ROOT/('assets/static-bake'+('' if family=='a' else '-'+family))
replace("OUT=ROOT/'assets/static-bake';WORK=ROOT/'work/static-bake'",f"OUT=Path({str(OUT)!r});WORK=ROOT/'work/lighting-quality-20261203/render/{name}'")
replace("(OUT/'scene.json.gz')",f"(Path({str(canonical)!r})/'scene.json.gz')")
replace('from denoise_bake_charts import denoise_hdr','from denoise_lightmap_v2 import denoise_hdr')
replace("'scripts/denoise_bake_charts.py'","'scripts/denoise_lightmap_v2.py'")
replace("SIZE=int(os.environ.get('STATIC_ATLAS_SIZE','1024'));SAMPLES=int(os.environ.get('STATIC_SAMPLES','2048'));RANGE=8.",f"SIZE={P['atlasSize']};SAMPLES={P['atlasSamples']};RANGE=8.")
replace('scale=.30',f"scale=.30*SIZE/1024")
replace('scene.cycles.max_bounces=5;scene.cycles.diffuse_bounces=4;scene.cycles.glossy_bounces=3;scene.cycles.transmission_bounces=4;scene.cycles.transparent_max_bounces=6',f"scene.cycles.max_bounces={P['maxBounces']};scene.cycles.diffuse_bounces={P['diffuseBounces']};scene.cycles.glossy_bounces={P['glossyBounces']};scene.cycles.transmission_bounces={P['transmissionBounces']};scene.cycles.transparent_max_bounces=8;scene.cycles.use_light_tree=True")
replace("'furnitureSamples':1024,'aoSamples':256",f"'furnitureSamples':{P['furnitureSamples']},'aoSamples':{P['aoSamples']}")
replace("'denoiser':'Open Image Denoise RT HDR per independent UV chart'",f"'denoiser':{P['denoiser']!r}")
replace("'bounces':4",f"'bounces':{P['diffuseBounces']}")
replace("SAMPLES if CURRENT!='ao' else 256",f"SAMPLES if CURRENT!='ao' else {P['aoSamples']}")
replace("1024 if CURRENT!='ao' else 256",f"{P['furnitureSamples']} if CURRENT!='ao' else {P['aoSamples']}")
replace("range(1 if CURRENT in ['sky','lamps'] else 0)","range(0)")
replace("scene.render.resolution_x=256;scene.render.resolution_y=128;scene.render.resolution_percentage=100;scene.cycles.samples=32",f"scene.render.resolution_x={P['reflectionWidth']};scene.render.resolution_y={P['reflectionHeight']};scene.render.resolution_percentage=100;scene.cycles.samples={P['reflectionSamples']}")
replace("reshape(128,256,4)",f"reshape({P['reflectionHeight']},{P['reflectionWidth']},4)")
replace("'reflections':{},'meshes':{}", "'reflections':{},'mobileReflections':{},'mobileAtlas':{},'meshes':{}")
replace("entry['reflections'][r['id']]={}","entry['reflections'][r['id']]={};entry['mobileReflections'][r['id']]={}")
replace("entry['reflections'][r['id']][CURRENT]=encode_png(f'{layout}-reflection-{r[\"id\"]}-{CURRENT}',pixels)",f"entry['reflections'][r['id']][CURRENT]=encode_png(f'{{layout}}-reflection-{{r[\"id\"]}}-{{CURRENT}}',pixels,precision=16)\n            entry['mobileReflections'][r['id']][CURRENT]=encode_png(f'{{layout}}-reflection-mobile-{{r[\"id\"]}}-{{CURRENT}}',area_reduce(area_reduce(pixels,{P['mobileReflectionWidth']},1),{P['mobileReflectionHeight']},0),precision=16)")
replace("entry['atlas'][CURRENT]=encode_png(f'{layout}-atlas-{CURRENT}',pixels,ao=CURRENT=='ao',precision=8 if CURRENT=='ao' else 16);", "entry['atlas'][CURRENT]=encode_png(f'{layout}-atlas-{CURRENT}',pixels,ao=CURRENT=='ao',precision=8 if CURRENT=='ao' else 16);entry['mobileAtlas'][CURRENT]=encode_png(f'{layout}-atlas-mobile-{CURRENT}',mobile_atlas(pixels),ao=CURRENT=='ao',precision=8 if CURRENT=='ao' else 16);")
helper=f'''
_high_size=SIZE
SIZE={P['mobileAtlasSize']}
MOBILE_CHARTS,MOBILE_DENSITY=pack()
SIZE=_high_size
def area_reduce(a,length,axis):
    a=np.moveaxis(a,axis,0);n=a.shape[0]
    if n==length:return np.moveaxis(a,0,axis)
    cumulative=np.concatenate([np.zeros_like(a[:1]),np.cumsum(a,axis=0)],axis=0)
    edges=np.linspace(0,n,length+1);lower=np.floor(edges).astype(np.int32);fraction=(edges-lower).reshape((-1,)+(1,)*(a.ndim-1))
    integrated=cumulative[lower]+a[np.minimum(lower,n-1)]*fraction
    return np.moveaxis(np.maximum(np.diff(integrated,axis=0)*(length/n),0),0,axis)
def mobile_atlas(values):
    result=np.zeros(({P['mobileAtlasSize']},{P['mobileAtlasSize']},3),dtype=np.float32)
    for bid,charts in CHARTS.items():
        for chart,target in zip(charts,MOBILE_CHARTS[bid]):
            assert chart['source']==target['source']
            x,y,w,h=chart['rect'];xx,yy,ww,hh=target['rect']
            small=area_reduce(area_reduce(values[y:y+h,x:x+w],ww,1),hh,0)
            result[yy-4:yy+hh+4,xx-4:xx+ww+4]=np.pad(small,((4,4),(4,4),(0,0)),mode='edge')
    return result
'''
replace("OLD_BY_ID={m['id']:m for m in OLD}","OLD_BY_ID={m['id']:m for m in OLD}\n"+helper)
if family!='a':
    replace("ROOT/'src/baked-lighting.json'",f"ROOT/'src/apartments/{family}/baked-lighting.json'")
    replace("'src/plan-layout.json'",f"'src/apartments/{family}/plan-layout.json'")
    replace("'src/bake-source.json'",f"'src/apartments/{family}/bake-source.json'")
    replace("'src/decor-preset-a.js'","'src/apartment-decor.js'")
    replace("o['bakeId']<14","o['bakeId']<len(SOURCE['layouts'][layout]['rooms'])")
if east:
    replace("SIZE="+str(P['atlasSize'])+";SAMPLES=", "for p in SITE['presets']:p['direction'][0]*=-1\nSIZE="+str(P['atlasSize'])+";SAMPLES=")
    replace("['sky','morning','noon','dusk','lamps','ao']","['morning','noon','dusk']")
    replace("['sky','morning','noon','dusk','lamps']","['morning','noon','dusk']")
prefix=('' if family=='a' else family+'-')+('east-' if east else '')
if prefix:replace("def encode_png(name,array,ao=False,precision=8):",f"def encode_png(name,array,ao=False,precision=8):\n    name={prefix!r}+name")
# Authoring code/hash are explicit; canonical base script remains reproducible.
exec(compile(source,str(base),'exec'),{'__file__':str(base),'__name__':'__main__'})
path=OUT/'static-lighting.json';d=json.loads(path.read_text(encoding='utf-8'))
for filename in ['scripts/bake_quality_lighting.py','scripts/lighting-quality-profile.json','scripts/denoise_lightmap_v2.py']:
    d['inputHashes'][filename]=h(ROOT/filename)
if family!='a':
    d['inputHashes'][f'src/apartments/{family}/apartment.json']=h(ROOT/f'src/apartments/{family}/apartment.json')
d['mobileAtlasSize']=P['mobileAtlasSize']
# The executed namespace is isolated above; retrieve chart mapping deterministically
# from a tiny repeat of the base packer, without any Blender scene mutation.
namespace={'OLD':json.loads((ROOT/('src/baked-lighting.json' if family=='a' else f'src/apartments/{family}/baked-lighting.json')).read_text())['maps'],'SIZE':P['mobileAtlasSize'],'math':__import__('math')}
function=source[source.index('def pack():'):source.index('CHARTS,DENSITY=pack();')]
exec(function,namespace);charts,density=namespace['pack']();d['mobileCharts']=charts;d['mobileRects']={k:v[0]['rect'] for k,v in charts.items()}
d['qualityBake']={'version':2,'authoringPath':'scripts/bake_quality_lighting.py','authoringSha256':h(Path(__file__)),'profilePath':'scripts/lighting-quality-profile.json','profileSha256':h(PROFILE),'profile':P,'mobileReduction':'linear HDR area integration per independent chart, then refill 4px gutter'}
d['authoringScriptSha256']=h(Path(__file__));d['baseScriptSha256']=h(base)
path.write_text(json.dumps(d,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
print('QUALITY_COMPLETE',name,d['seconds'],path.stat().st_size,flush=True)

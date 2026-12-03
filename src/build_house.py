from lighting_package import validate_quality, authoring, EAST_FIELDS, hydrate_standalone
"""Build the complete offline viewer and GitHub Pages assets, with no CDN."""
from pathlib import Path
import shutil
import json
import base64
import hashlib
from wall_junctions import junction_fills
from split_resources import publish,finish
from building_envelope import profile as envelope_profile

SOURCE = Path(__file__).resolve().parent
ROOT = SOURCE.parent
OUTPUT = ROOT / 'docs'
OUTPUT.mkdir(exist_ok=True)
html = (SOURCE / 'house.template.html').read_text(encoding='utf-8')
html = html.replace('/*__STARTUP__*/', (SOURCE/'startup.js').read_text(encoding='utf-8'))
building_profile = json.loads((SOURCE/'building-profile.json').read_text(encoding='utf-8'))
if (building_profile['floorRange'][-1] != building_profile['maxFloors']
        or len(building_profile['buildings']) != building_profile['buildingCount']
        or max(b['floors'] for b in building_profile['buildings']) != building_profile['maxFloors']):
    raise ValueError('Building floor range and maximum must agree')
html = html.replace('/*__BUILDING_PROFILE__*/', json.dumps(building_profile, ensure_ascii=False).replace('</', '<\\/'))
catalogue=json.loads((SOURCE/'residence-catalogue.json').read_text(encoding='utf-8'))
html=html.replace('/*__RESIDENCE_CATALOGUE__*/',json.dumps(catalogue,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
site_environment = json.loads((SOURCE/'site-environment.json').read_text(encoding='utf-8'))
site_environment['residenceEnvelopes']={family:envelope_profile(family) for family in ['b','c']}
site_environment['hostEnvelope']={**site_environment['residenceEnvelopes']['c'],'activeUnit':'a-west','activeCentre':[3.1,6.25]}
floor_counts = {b['id']: b['floors'] for b in building_profile['buildings']}
if set(floor_counts) != {b['id'] for b in site_environment['buildings']}:
    raise ValueError('Building profile and site environment must contain the same buildings')
for building in site_environment['buildings']:
    building['floors'] = floor_counts[building['id']]
if (site_environment['defaultBuilding'] != building_profile['currentBuilding']
        or site_environment['defaultResidence']['building'] != site_environment['defaultBuilding']
        or site_environment['defaultResidence']['floor'] != building_profile['defaultFloor']
        or site_environment['defaultResidence']['unit'] != building_profile['defaultUnit']
        or site_environment['defaultResidence']['apartment'] != f"{building_profile['defaultFloor']:02d}{building_profile['defaultUnit']}"):
    raise ValueError('Default building, floor and unit must agree')
for item in site_environment['sources']:
    if hashlib.sha256((ROOT/item['file']).read_bytes()).hexdigest() != item['sha256']:
        raise ValueError(f'Environment reference changed: {item["id"]}')
html = html.replace('/*__SITE_ENVIRONMENT__*/', json.dumps(site_environment, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/'))
html = html.replace('/*__SITE_CONTEXT__*/', (SOURCE/'building-envelope.js').read_text(encoding='utf-8')+'\n'+(SOURCE/'site-context.js').read_text(encoding='utf-8'))
html = html.replace('/*__FALLBACK_PLAN__*/', (ROOT/'plans/restored-floor-plan.svg').read_text(encoding='utf-8'))
html = html.replace('/*__APPRECIATION_IMAGE__*/', 'data:image/png;base64,' + base64.b64encode((ROOT/'assets/wechat-appreciation.png').read_bytes()).decode('ascii'))
for marker, filename in [('THREE','three.min.js'),('ORBIT','OrbitControls.js'),('LUCIDE','lucide-lite.js'),('FXAA','FXAAShader.js'),('REBUILD_ASSETS','asset-rebuild.js'),('RENDER_QUALITY','render-quality.js'),('DEBUG_VIEW','debug-view.js'),('STATIC_LIGHTING','static-lighting.js'),('AUTO_EXPOSURE','auto-exposure.js'),('ENVIRONMENT','environment.js'),('INTERIOR','interior.js'),('DECOR_PRESET_A','decor-preset-a.js'),('APARTMENT_DECOR','apartment-decor.js'),('SETTINGS_STORAGE','settings-storage.js'),('APPRECIATION','appreciation.js')]:
    html = html.replace('/*__'+marker+'__*/', (SOURCE/filename).read_text(encoding='utf-8').replace('</script', '<' + chr(92) + '/script'))
html = html.replace('/*__SITE__*/', (SOURCE/'solar-presets.json').read_text(encoding='utf-8'))
html = html.replace('/*__PLAN_LAYOUT__*/', (SOURCE/'plan-layout.json').read_text(encoding='utf-8'))
html = html.replace('/*__WALL_JUNCTIONS__*/', json.dumps(junction_fills(json.loads((SOURCE/'plan-layout.json').read_text(encoding='utf-8'))),separators=(',',':')))
html = html.replace('/*__SURFACE_OWNERSHIP__*/', (SOURCE/'surface-ownership.js').read_text(encoding='utf-8'))
html = html.replace('/*__CLOUD_CONFIG__*/', (SOURCE/'cloud-config.json').read_text(encoding='utf-8'))
static_contents=(ROOT/'assets/static-bake/static-lighting.json').read_text(encoding='utf-8')
static_data=json.loads(static_contents)
validate_quality(static_data)
static_script=ROOT/'scripts/bake_static_cycles.py'
if static_data['scriptSha256'] != hashlib.sha256(static_script.read_text(encoding='utf-8').encode()).hexdigest():
    raise RuntimeError('Static lighting is stale; regenerate using bake_static_cycles.py')
for filename,expected_hash in static_data['inputHashes'].items():
    if hashlib.sha256((ROOT/filename).read_text(encoding='utf-8').encode()).hexdigest()!=expected_hash:
        raise RuntimeError(f'Static lighting scene is stale: {filename}; export and rebake')
east_path=ROOT/'assets/static-bake-east/static-lighting.json'
east_data=json.loads(east_path.read_text(encoding='utf-8'))
validate_quality(east_data)
def source_hash(path):
    return hashlib.sha256((ROOT/path).read_text(encoding='utf-8').encode()).hexdigest()
for key,path in [('authoringScriptSha256',authoring(east_data,'scripts/bake_east_lighting.py')),('baseScriptSha256','scripts/bake_static_cycles.py'),('sharedWestPackageSha256','assets/static-bake/static-lighting.json')]:
    if east_data[key]!=source_hash(path):
        raise RuntimeError(f'East static lighting is stale: {path}')
for filename,expected_hash in east_data['inputHashes'].items():
    if source_hash(filename)!=expected_hash:
        raise RuntimeError(f'East static scene is stale: {filename}')
for key in ['rects','charts','atlasSize','doorReference']+(['mobileCharts','mobileRects','mobileAtlasSize'] if static_data.get('qualityBake') else []):
    if east_data[key]!=static_data[key]:
        raise RuntimeError(f'East/west canonical bake mismatch: {key}')
static_data['east']={'layouts':{name:{key:value for key,value in layout.items() if key in EAST_FIELDS} for name,layout in east_data['layouts'].items()}}
html = html.replace('/*__STATIC_LIGHTING_DATA__*/', json.dumps(static_data,separators=(',',':')))
east_solar=json.loads((SOURCE/'baked-lighting-east-solar.json').read_text(encoding='utf-8'))
for filename,expected_hash in east_solar['sourceHashes'].items():
    if source_hash(filename)!=expected_hash:
        raise RuntimeError(f'East solar bake is stale: {filename}')
html = html.replace('/*__EAST_SOLAR__*/', json.dumps(east_solar,separators=(',',':')))
html = html.replace('/*__BAKED_LIGHTING__*/', (SOURCE/'baked-lighting.json').read_text(encoding='utf-8'))
for marker, filename in [('REBUILD_MODELS','models.json'),('REBUILD_MATERIALS','material-assets.json')]:
    contents=(ROOT/'assets/rebuild'/filename).read_text(encoding='utf-8')
    script=ROOT/'scripts'/('rebuild_scene_assets.py' if marker=='REBUILD_MODELS' else 'prepare_rebuild_materials.py')
    if json.loads(contents)['authoringScriptSha256'] != hashlib.sha256(script.read_text(encoding='utf-8').encode()).hexdigest():
        raise RuntimeError(f'Rebuild asset is stale; regenerate using {script.name}')
    html = html.replace('/*__'+marker+'__*/', contents)
html = html.replace('/*__MOBILE_CHECK__*/', (SOURCE/'mobile-check.js').read_text(encoding='utf-8').replace('</script', '<' + chr(92) + '/script'))
if '/*__' in html:
    raise RuntimeError('Unresolved template marker')
(ROOT/'work/resource-build').mkdir(parents=True,exist_ok=True)
if '--standalone' in __import__('sys').argv:
    (ROOT/'work/resource-build/89a-standalone.html').write_text(hydrate_standalone(html),encoding='utf-8')
(OUTPUT/'index.html').write_text(publish(html), encoding='utf-8',newline='\n')
(OUTPUT/'.nojekyll').touch()
(OUTPUT/'plans').mkdir(exist_ok=True)
for extension in ['svg','pdf','png']:
    shutil.copy2(ROOT/('plans/restored-floor-plan.'+extension), OUTPUT/'plans'/('restored-floor-plan.'+extension))
print(f'Built {OUTPUT / "index.html"} ({(OUTPUT/"index.html").stat().st_size:,} byte shell)')

from apartment_build import write_variants
import sys
write_variants(html,preview="--preview-apartments" in sys.argv)
finish()

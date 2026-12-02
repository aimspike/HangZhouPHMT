"""Only three beds and their bedside tables move; preserve the bare scene."""
from pathlib import Path
import json, gzip, subprocess

ROOT = Path(__file__).resolve().parents[1]
BASE = 'd56452a'
def old(path):
    return subprocess.check_output(['git', 'show', f'{BASE}:{path}'], cwd=ROOT)
def read(path):
    return (ROOT / path).read_bytes()
def scene(body):
    return json.loads(gzip.decompress(body))

files = ['src/interior.js', 'src/plan-layout.json', 'src/bake-source.json',
         'src/baked-lighting.json', 'src/baked-lighting-east-solar.json',
         'src/decor-preset-a.js', 'assets/rebuild/models.json',
         'assets/static-bake/static-lighting.json',
         'assets/static-bake-east/static-lighting.json']
for family in ('b', 'c'):
    prefix = f'src/apartments/{family}/'
    files += [prefix + name for name in ('plan-layout.json', 'apartment.json',
              'bake-source.json', 'baked-lighting.json', 'baked-east-solar.json', 'bake-manifest.json')]
    before = scene(old(f'assets/static-bake-{family}/scene.json.gz'))
    current = scene(read(f'assets/static-bake-{family}/scene.json.gz'))
    assert before['layouts']['bare'] == current['layouts']['bare'], family
    for layout in ('a', 'a-mobile'):
        a, b = before['layouts'][layout], current['layouts'][layout]
        for key in ('materials', 'rooms', 'lamps', 'finishes', 'doors', 'snapshot'):
            assert a[key] == b[key], (family, layout, key)
        assert [o for o in a['objects'] if not o['isDecor']] == [o for o in b['objects'] if not o['isDecor']]
    for side in ('', '-east'):
        path = f'assets/static-bake-{family}{side}/static-lighting.json'
        a, b = json.loads(old(path)), json.loads(read(path))
        assert a['layouts']['bare'] == b['layouts']['bare'], path
        assert a['doorReference'] == b['doorReference']
for file in files:
    assert read(file).replace(b'\r\n', b'\n') == old(file).replace(b'\r\n', b'\n'), file

report = {'result': 'passed', 'baseline': BASE, 'unchangedFiles': files,
          'bareSceneAndLightingExact': True, 'allDoorsAndArchitectureUnchanged': True,
          'aSceneAndLightingUnchanged': True,
          'scope': 'B master/second and C second bed plus bedside tables; actual headboard contact checked in browser.'}
(ROOT / 'validation/headboard-source-equality.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
print('Verified A, architecture, doors, bare scenes and bare lighting unchanged')

"""Prove the scope of the fit-out change against its committed baseline."""
from pathlib import Path
import gzip, hashlib, json, subprocess

ROOT = Path(__file__).resolve().parents[1]
BASE = '8a32f24'

def old(path):
    return subprocess.check_output(['git', 'show', f'{BASE}:{path}'], cwd=ROOT)

def read(path):
    return (ROOT / path).read_bytes()

def scene(body):
    return json.loads(gzip.decompress(body))

unchanged = ['src/plan-layout.json', 'src/bake-source.json', 'src/decor-preset-a.js',
             'assets/rebuild/models.json', 'src/baked-lighting.json',
             'src/baked-lighting-east-solar.json']
for family in ('b', 'c'):
    prefix = f'src/apartments/{family}/'
    before = json.loads(old(prefix + 'plan-layout.json'))
    current = json.loads(read(prefix + 'plan-layout.json'))
    assert {k: v for k, v in before.items() if k != 'doors'} == {
        k: v for k, v in current.items() if k != 'doors'}
    for a, b in zip(before['doors'], current['doors']):
        for k in ('id', 'axis', 'fixed', 'start', 'end', 'depth'):
            assert a[k] == b[k], (family, a['id'], k)
    unchanged += [prefix + p for p in ('apartment.json', 'bake-source.json',
                                      'baked-lighting.json', 'baked-east-solar.json')]
    actual = scene(read(f'assets/static-bake-{family}/scene.json.gz'))
    snapshot = json.loads(read(prefix + 'bake-source.json'))
    assert all(layout['snapshot'] == snapshot for layout in actual['layouts'].values())
for path in unchanged:
    assert read(path).replace(b'\r\n', b'\n') == old(path).replace(b'\r\n', b'\n'), path

# The optional hinge parameters do not apply to A. The final browser export
# must equal its existing offline scene in every layout, not only a hash list.
a_export = ROOT / 'work/middle-design-20261202/a-export/scene.json.gz'
assert scene(a_export.read_bytes()) == scene(read('assets/static-bake/scene.json.gz'))
for package in ('static-bake', 'static-bake-east'):
    path = f'assets/{package}/static-lighting.json'
    a, b = json.loads(old(path)), json.loads(read(path))
    for key in ('inputHashes', 'sharedWestPackageSha256'):
        a.pop(key, None)
        b.pop(key, None)
    assert a == b, package

result = {'result': 'passed', 'baseline': BASE, 'unchangedFiles': unchanged,
          'originalOpeningsUnchanged': True, 'aActualLayoutsExact': ['bare', 'a', 'a-mobile'],
          'aLightingPayloadUnchanged': True,
          'bAndCArchitectureSnapshotExact': True, 'fallbackBakeUnchanged': True,
          'scope': 'B/C furniture and door parking only; existing architecture and A lighting retained.'}
(ROOT / 'validation/middle-decor-source-equality.json').write_text(
    json.dumps(result, indent=2) + '\n', encoding='utf-8')
print('Verified original walls/openings, A scene/lighting, and B/C architectural snapshots')

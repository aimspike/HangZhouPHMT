"""Check the deployed cutaway update, changed resources and report bytes."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
import gzip
import hashlib
import json
import os
import subprocess
import sys
import time
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://aimspike.github.io/HangZhouPHMT/preview/main/'
EXPECTED = os.environ['COLD_EXPECTED_SHA']
RELEASE = os.environ['COLD_RELEASE_SHA']
checkpoint_path = ROOT / 'validation/cold-start-public-assets.json'
checkpoint = json.loads(checkpoint_path.read_text(encoding='utf-8')) if os.environ.get('COLD_RESUME') == '1' and checkpoint_path.exists() else None
report = {'url': BASE, 'expectedCommit': EXPECTED, 'expectedRelease': RELEASE,
          'documents': [], 'assets': [], 'reportFiles': [], 'result': 'incomplete'}


def get(relative):
    for attempt in range(3):
        try:
            request = urllib.request.Request(BASE + relative, headers={
                'Accept-Encoding': 'gzip', 'User-Agent': 'PHMT-cold-start-validation'})
            with urllib.request.urlopen(request, timeout=45) as response:
                wire = response.read()
                encoding = response.headers.get('Content-Encoding', 'identity')
                body = gzip.decompress(wire) if encoding == 'gzip' else wire
                return body, {'wireBytes': len(wire), 'decodedBytes': len(body),
                              'encoding': encoding, 'status': response.status}
        except Exception:
            if attempt == 2:
                raise
            time.sleep(attempt + 1)


def check_file(relative, expected):
    body, info = get(relative)
    digest = hashlib.sha256(body).hexdigest()
    assert digest == expected, relative
    return {'path': relative, 'sha256': digest, **info}


try:
    meta = json.loads(get('deployment.json?verify=' + EXPECTED)[0])
    assert meta == {'branch': 'main', 'commit': EXPECTED}, meta
    report['deployment'] = meta
    sys.path.insert(0, str(ROOT / 'scripts'))
    from assemble_pages import preview_document
    for relative in ['', 'apartments/b/', 'apartments/c/']:
        body, info = get(relative)
        wanted = preview_document(ROOT / 'docs' / relative, 'main', 'main').encode()
        assert body == wanted, relative
        report['documents'].append({'path': relative + 'index.html',
                                    'sha256': hashlib.sha256(body).hexdigest(), **info})
    for name in ['resource-inventory.json', 'resource-sw.js']:
        report['documents'].append(check_file(name, hashlib.sha256(
            (ROOT / 'docs' / name).read_bytes()).hexdigest()))

    inventory = json.loads((ROOT / 'docs/resource-inventory.json').read_text(encoding='utf-8'))['assets']
    baseline_commit = '6577d208097488471f7cd6757caae089d1525704'
    baseline = json.loads(subprocess.check_output(
        ['git', 'show', baseline_commit + ':docs/resource-inventory.json'], cwd=ROOT))['assets']
    changed = {k: v for k, v in inventory.items() if baseline.get(k) != v}
    unchanged = {k: v for k, v in inventory.items() if baseline.get(k) == v}
    report['baseline'] = {'commit': baseline_commit,
                          'evidence': 'work/release-check-20261208/public-integrity.json',
                          'scope': 'Unchanged inventory records inherit earlier public checks; not downloaded again.'}
    proof_path = ROOT / os.environ.get('COLD_BASELINE_PROOF', report['baseline']['evidence'])
    proof_bytes = proof_path.read_bytes()
    proof = json.loads(proof_bytes)
    assert proof['result'] == 'passed'
    verified = {x['file']: x for x in proof['assets']}
    for name, record in unchanged.items():
        assert verified[name]['sha256'] == record['sha256'] and verified[name]['bytes'] == record['bytes'], name
    report['baseline']['evidenceSha256'] = hashlib.sha256(proof_bytes).hexdigest()
    report['inheritedRecords'] = [{'file': k, 'bytes': v['bytes'], 'sha256': v['sha256']}
                                  for k, v in sorted(unchanged.items())]
    report['unchangedAssets'] = len(unchanged)
    report['changedAssets'] = len(changed)
    checked = {}
    if checkpoint and checkpoint.get('expectedCommit') == EXPECTED:
        for row in checkpoint.get('assets', []):
            name = row['path'].removeprefix('runtime/')
            record = changed.get(name)
            if record and row.get('status') == 200 and row['sha256'] == record['sha256'] and row['decodedBytes'] == record['bytes']:
                checked[name] = row
        report['assets'].extend(checked.values())
    report['resumedSameDeploymentRecords'] = len(checked)
    with ThreadPoolExecutor(max_workers=6) as pool:
        futures = [pool.submit(check_file, 'runtime/' + name, entry['sha256'])
                   for name, entry in changed.items() if name not in checked]
        for future in as_completed(futures):
            report['assets'].append(future.result())
            if len(report['assets']) % 200 == 0:
                print('Matched changed runtime', len(report['assets']), flush=True)
    report['assets'].sort(key=lambda x: x['path'])
    report['changedDecodedBytes'] = sum(x['decodedBytes'] for x in report['assets'])
    report['changedWireBytes'] = sum(x['wireBytes'] for x in report['assets'])

    report_paths = sorted((ROOT / 'docs/quality-report/cold-start-cutaway').iterdir())
    report_paths += [ROOT / 'docs/quality-report/index.html', ROOT / 'docs/quality-report/report-index.json']
    for path in report_paths:
        committed = subprocess.check_output(['git', 'show', 'HEAD:' + path.relative_to(ROOT).as_posix()], cwd=ROOT)
        report['reportFiles'].append(check_file(path.relative_to(ROOT / 'docs').as_posix(),
                                                hashlib.sha256(committed).hexdigest()))
    release_meta = json.loads(get('../../deployment.json')[0])
    assert release_meta == {'branch': 'release', 'commit': RELEASE}, release_meta
    report['release'] = release_meta
    release_body, info = get('../../')
    expected_release = subprocess.check_output(['git', 'show', RELEASE + ':docs/index.html'], cwd=ROOT)
    assert release_body == expected_release
    report['releaseDocument'] = {'sha256': hashlib.sha256(release_body).hexdigest(), **info}
    assert subprocess.check_output(['git', 'ls-remote', 'origin', 'refs/heads/release'], cwd=ROOT).decode().split()[0] == RELEASE
    report['result'] = 'passed'
finally:
    (ROOT / 'validation/cold-start-public-assets.json').write_text(
        json.dumps(report, indent=2) + '\n', encoding='utf-8')
print('Public update matched', len(report['assets']), 'runtime files and',
      len(report['reportFiles']), 'report files; release unchanged', flush=True)

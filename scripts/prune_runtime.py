"""Prune obsolete hashed delivery files after a successful complete build.

Dry-run by default. Apply first archives every candidate under work/, verifies
the archive, and removes only regular files directly inside docs/runtime.
Canonical assets, historical reports, media and Git history are untouched.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
RUNTIME = ROOT / 'docs/runtime'
HASHED = re.compile(r'[a-z0-9-]+-[0-9a-f]{20}\.(?:json|js|bin|png|webp|jpg|svg)')

def digest(body):
    return hashlib.sha256(body).hexdigest()

def plan():
    inventory = json.loads((ROOT / 'docs/resource-inventory.json').read_text(encoding='utf-8'))['assets']
    for name, record in inventory.items():
        path = RUNTIME / name
        if Path(name).name != name or not HASHED.fullmatch(name) or path.is_symlink():
            raise ValueError(f'Unsafe inventory entry: {name}')
        body = path.read_bytes()
        if len(body) != record['bytes'] or digest(body) != record['sha256']:
            raise ValueError(f'Current resource invalid: {name}; build and verify before pruning')
    # Keep explicit references in published pages/scripts/styles, including old
    # reports. Evidence JSON filenames describe previous versions, not live URLs.
    references = {}
    for page in (ROOT / 'docs').rglob('*'):
        if not page.is_file() or page.suffix not in {'.html', '.js', '.css', '.svg'} or RUNTIME in page.parents:
            continue
        for name in set(HASHED.findall(page.read_text(encoding='utf-8', errors='replace'))):
            references.setdefault(name, []).append(page.relative_to(ROOT).as_posix())
    candidates, retained = [], []
    for path in sorted(RUNTIME.iterdir()):
        if not path.is_file() or path.is_symlink() or not HASHED.fullmatch(path.name):
            raise ValueError(f'Unexpected runtime entry; review manually: {path.name}')
        if path.name in inventory:
            continue
        if path.name in references:
            retained.append({'file': path.name, 'referencedBy': references[path.name]})
            continue
        candidates.append({'file': path.name, 'bytes': path.stat().st_size, 'sha256': digest(path.read_bytes())})
    return {'version': 1, 'currentFiles': len(inventory), 'currentBytes': sum(v['bytes'] for v in inventory.values()),
            'inventorySha256': digest((ROOT / 'docs/resource-inventory.json').read_bytes()),
            'removeFiles': len(candidates), 'removeBytes': sum(v['bytes'] for v in candidates),
            'retainedLegacyReferences': retained, 'candidates': candidates}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    parser.add_argument('--backup', type=Path, help='New .zip path under this repository work/; required for --apply')
    parser.add_argument('--report', type=Path, default=Path('work/runtime-cleanup-plan.json'))
    args = parser.parse_args()
    report_path = (ROOT / args.report).resolve()
    work = (ROOT / 'work').resolve()
    if not report_path.is_relative_to(work):
        raise ValueError('Cleanup reports must stay under work/')
    report = plan()
    if args.apply:
        if not args.backup:
            raise ValueError('--apply requires --backup under work/')
        backup = (ROOT / args.backup).resolve()
        if not backup.is_relative_to(work) or backup.suffix != '.zip' or backup.exists():
            raise ValueError('Backup must be a new .zip file under work/')
        # Resolve and validate every target before creating the archive or deleting.
        targets = []
        for entry in report['candidates']:
            target = (RUNTIME / entry['file']).resolve()
            if target.parent != RUNTIME.resolve() or target.is_symlink():
                raise ValueError('Cleanup target escaped docs/runtime')
            targets.append((target, entry))
        backup.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(backup, 'x', compression=zipfile.ZIP_STORED) as archive:
            for target, entry in targets:
                archive.write(target, 'runtime/' + entry['file'])
            archive.writestr('manifest.json', json.dumps(report, indent=2) + '\n')
        with zipfile.ZipFile(backup) as archive:
            for target, entry in targets:
                if digest(archive.read('runtime/' + entry['file'])) != entry['sha256']:
                    raise ValueError('Backup verification failed; nothing removed')
        for target, entry in targets:
            if digest(target.read_bytes()) != entry['sha256']:
                raise ValueError('File changed during cleanup; stop and preserve it')
            target.unlink()
        report.update({'applied': True, 'backup': str(backup), 'backupVerified': True,
                       'remainingRuntimeFiles': len(list(RUNTIME.iterdir()))})
    else:
        report['applied'] = False
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8', newline='\n')
    print(json.dumps({k: v for k, v in report.items() if k != 'candidates'}, indent=2))

if __name__ == '__main__':
    main()

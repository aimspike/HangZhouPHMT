"""Validate archived provenance, privacy derivatives, page locators and ZIP bytes."""
from pathlib import Path
import hashlib
import json
import re
import zipfile

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / 'references/phmt/window-change-2025'
PUBLIC = ROOT / 'docs/library/window-change-2025'


def check():
    data = json.loads((LIB / 'manifest.json').read_text(encoding='utf-8'))
    hashes = json.loads((LIB / 'assets.sha256.json').read_text(encoding='utf-8'))
    assert len(data['items']) == 6
    assert sum(len(x['files']) for x in data['items']) == 10
    assert sum(x['pages'] for x in data['items']) == 41
    assert sum(len(x['previews']) for x in data['items']) == 41
    assert len(hashes) == 57
    private_hashes = set()
    source_pdf_pages = 0
    for item in data['items']:
        for file in item['files']:
            path = LIB / file['file']
            assert path.stat().st_size == file['bytes']
            assert hashlib.sha256(path.read_bytes()).hexdigest() == file['sha256']
            assert re.fullmatch('[0-9a-f]{64}', file['source_sha256'])
            if item['id'] in ['W03', 'W05']:
                private_hashes.add(file['source_sha256'])
                assert file['source_sha256'] != file['sha256']
            if path.suffix == '.pdf':
                reader = PdfReader(path)
                assert len(reader.pages) == file['pages']
                source_pdf_pages += len(reader.pages)
                assert not reader.metadata or not any(reader.metadata.values())
                assert not reader.attachments
                assert not reader.get_fields()
                for page in reader.pages:
                    assert not page.get('/Annots')
                    if item['id'] in ['W03', 'W05']:
                        assert not page.extract_text().strip()
                        assert len(page.images) == 1
        for index, preview in enumerate(item['previews']):
            assert preview['booklet_page'] == item['booklet_pages'][index]
            assert (LIB / preview['file']).is_file()
    assert source_pdf_pages == 36
    plan = PdfReader(LIB / data['items'][0]['files'][0]['file'])
    page8 = re.sub(r'\s+', '', plan.pages[7].extract_text())
    assert '客厅900mm高窗台窗户变更为落地窗' in page8
    assert '内衬墙' in page8
    assert '最终以规划批复意见为准' in re.sub(r'\s+', '', plan.pages[0].extract_text())
    booklet = PdfReader(LIB / 'window-change-dossier.pdf')
    assert len(booklet.pages) == 45 and len(booklet.outline) == 10
    assert data['items'][0]['booklet_pages'][7] == 12
    assert data['items'][5]['booklet_pages'] == list(range(33, 46))
    with zipfile.ZipFile(LIB / 'window-change-reviewed.zip') as package:
        assert package.testzip() is None and len(package.namelist()) == 56
        for name in package.namelist():
            rel = name.removeprefix('window-change-2025/')
            blob = package.read(name)
            assert hashlib.sha256(blob).hexdigest() == hashes[rel]
            assert hashlib.sha256(blob).hexdigest() not in private_hashes
    for name, expected in hashes.items():
        blob = (LIB / name).read_bytes()
        assert hashlib.sha256(blob).hexdigest() == expected
        assert (PUBLIC / name).read_bytes() == blob
        assert expected not in private_hashes
    policy = json.loads((ROOT / 'scripts/privacy-blocked-paths.json').read_text(encoding='utf-8'))
    assert all(not (ROOT / path).exists() for path in policy['paths'])
    assert hashlib.sha256((ROOT / policy['allowedAccountImage']).read_bytes()).hexdigest() == policy['allowedAccountImageSha256']
    base = json.loads((ROOT / 'references/phmt/drawings/manifest.json').read_text(encoding='utf-8'))
    assert next(x for x in base['leads'] if x['id'] == 'L03')['archived_url'] == '../window-change-2025/'
    report = {'date': '2026-11-30', 'result': 'passed', 'entries': 6, 'sourceFiles': 10,
              'sourcePagesAndImages': 41, 'sourcePdfPages': 36, 'bookletPages': 45,
              'bookmarks': 10, 'zipMembers': 56, 'publicResources': 57,
              'livingRoomEvidenceSourcePage': 8, 'livingRoomEvidenceBookletPage': 12,
              'personalSampleSourceHashesAbsent': True, 'sourcePdfMetadataCleared': True,
              'redactedPdfHiddenTextAndOriginalImagesRemoved': True,
              'appreciationQrUnchanged': True,
              'evidenceLimit': 'Public consultation materials obtained; approval and final as-built window details not obtained.'}
    (ROOT / 'validation/window-change-archive.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report))


if __name__ == '__main__':
    check()

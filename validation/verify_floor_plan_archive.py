"""Check the shipped atlas, evidence provenance, exports and original boundaries."""
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile

from PIL import Image
from pypdf import PdfReader

ROOT=Path(__file__).resolve().parents[1]
LIB=ROOT/'references/phmt/floor-plans'
PUBLIC=ROOT/'docs/library/floor-plans'


def digest(blob):
    return hashlib.sha256(blob).hexdigest()


def check():
    data=json.loads((LIB/'manifest.json').read_text(encoding='utf-8'))
    assert [p['id'] for p in data['plans']]==['A','B','C']
    baseline=json.loads(subprocess.check_output(['git','show','bd789d642820e3c6de6e7ccb06df1fdbf28b968d:references/phmt/floor-plans/manifest.json'],cwd=ROOT))
    assert data['plans'][1:]==baseline['plans'][1:], 'B/C drawing data unchanged'
    for orientation in ['source','mirror']:
        current=(LIB/f'assets/A-notice-{orientation}.svg').read_text(encoding='utf-8')
        assert '落地窗顶约2200mm' in current and '层高固定3000mm' in current and '仍设900mm高内衬墙' not in current
    assert len(data['sources'])==5
    for source in data['sources']:
        assert digest((ROOT/source['repo_path']).read_bytes())==source['sha256']
    assert [p['notice_page'] for p in data['plans']]==[8,9,10]
    assert [p['scope_page'] for p in data['plans']]==[2,6,10]
    assert [p['selected'] for p in data['plans']]==['方案4','方案2','方案2']
    for p in data['plans']:
        for chain in p['walls']:
            for a,b in zip(chain,chain[1:]):
                assert a[0]==b[0] or a[1]==b[1], 'nonorthogonal wall'
        for asset in p['extracts'].values():
            with Image.open(LIB/asset) as image: assert min(image.size)>100
    for asset in (LIB/'assets').glob('*.png'):
        with Image.open(asset) as image: assert image.size==(720,850)
    assert len(list((LIB/'assets').glob('*.svg')))==18
    assert len(list((LIB/'assets').glob('*.png')))==18
    pdf=PdfReader(LIB/'floor-plans.pdf')
    assert len(pdf.pages)==8
    text=''.join(p.extract_text() for p in pdf.pages)
    for expected in ['900mm','65-A','方案4','方案2','1350','2350','竣工']:
        assert expected in text,expected
    assert not pdf.get_fields() and not pdf.attachments
    assert all(len(p.extract_text())>150 for p in pdf.pages)
    hashes=json.loads((LIB/'assets.sha256.json').read_text(encoding='utf-8'))
    assert len(hashes)==57
    for name,h in hashes.items():
        assert digest((LIB/name).read_bytes())==h
        assert (LIB/name).read_bytes()==(PUBLIC/name).read_bytes()
    with zipfile.ZipFile(LIB/'floor-plans-reviewed.zip') as z:
        assert len(z.namelist())==58 and z.testzip() is None
        for name in z.namelist():
            rel=name.removeprefix('floor-plans/')
            assert z.read(name)==(LIB/rel).read_bytes()
            assert not any(v in name for v in ['.local/','work/','apartment-original'])
    # Original archived sources remain intact while the A user revision updates the viewer.
    protected=['references/phmt/drawings/files','references/phmt/window-change-2025/files','references/phmt/window-change-2025/window-change-dossier.pdf']
    assert not subprocess.check_output(['git','diff','HEAD','--name-only','--',*protected],cwd=ROOT).strip()
    policy=json.loads((ROOT/'scripts/privacy-blocked-paths.json').read_text(encoding='utf-8'))
    assert all(not (ROOT/p).exists() for p in policy['paths'])
    result={'date':'2026-12-01','result':'passed','sourceFiles':5,'planFamilies':3,
            'orientationsPerPlan':2,'evidenceStatesPerPlan':3,'svg':18,'png':18,
            'pdfPages':8,'zipMembers':58,'hashedResources':57,
            'allWallsOrthogonal':True,'pdfChineseTextExtracted':True,
            'sourceFilesUnchanged':True,'aSillWallRemoved':True,'aRevisionSyncedToViewer':True,
            'privateBlockedFilesAbsent':True,'sourcePdf':data['sources'][3]['repo_path'],
            'windowNoticePages':[8,9,10],'enclosureScopePages':[2,6,10],
            'limitation':'Diagram pixels, not surveyed model coordinates; scope/approval/as-built nodes and A height conflict remain open.'}
    (ROOT/'validation/floor-plans-archive.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':check()

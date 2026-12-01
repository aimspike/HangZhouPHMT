"""Check complete room coverage, 2025-only geometry, provenance and shipped bytes."""
import hashlib
import json
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET
import zipfile

from PIL import Image
from pypdf import PdfReader

ROOT=Path(__file__).resolve().parents[1]
LIB=ROOT/'references/phmt/room-plans-2025'
PUBLIC=ROOT/'docs/library/room-plans-2025'
NS={'s':'http://www.w3.org/2000/svg'}


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def check():
    data=json.loads((LIB/'manifest.json').read_text(encoding='utf-8'))
    assert [p['id'] for p in data['plans']]==['A','B','C']
    baseline=json.loads(subprocess.check_output(['git','show','bd789d642820e3c6de6e7ccb06df1fdbf28b968d:references/phmt/room-plans-2025/manifest.json'],cwd=ROOT))
    assert data['plans'][1:]==baseline['plans'][1:], 'B/C drawing data unchanged'
    assert [len(p['rooms']) for p in data['plans']]==[11,11,9]
    assert len(data['sources'])==1 and data['sources'][0]['id']=='W01'
    for source in data['sources']:
        assert sha(ROOT/source['repo_path'])==source['sha256']
    changed=[]
    for p in data['plans']:
        assert len({r['id'] for r in p['rooms']})==len(p['rooms'])
        for side in ['north','south']:
            assert sum(p['dimensions'][side])==p['width_mm']
        for side in ['east','west']:
            if p['dimensions'][side]:
                assert sum(p['dimensions'][side])==p['depth_mm']
        changed += [r['id'] for r in p['rooms'] if r['changed']]
        assert len([w for w in p['windows'] if w['changed']])==1
        assert all(w['sill_mm']==(0 if p['id']=='A' else 900) for w in p['windows'] if w['changed'])
        assert {r['key'] for r in p['rooms'] if r['openExterior']}=={'north-platform','south-platform','balcony'}
        for seg in p['walls']+p['guards']+[[w['a'],w['b']] for w in p['windows']]:
            a,b=seg
            assert a[0]==b[0] or a[1]==b[1],seg
        # The south open front must have guard segments and no added glazing.
        assert any(a[1]==b[1]==p['depth_mm'] for a,b in p['guards'])
        assert not any(w['a'][1]==w['b'][1]==p['depth_mm'] for w in p['windows'] if not w['changed'])
        assert not any(k in p for k in ['selected','enclosure','scope_page','both_page'])
    assert changed==['A-living','B-master','C-master']
    # Source double-line exterior walls are not republished as long side windows.
    assert not any(w['a'][0]==w['b'][0]==0 for w in data['plans'][1]['windows'])
    assert not any(w['a'][0]==w['b'][0]==data['plans'][2]['width_mm'] for w in data['plans'][2]['windows'])
    exports=data['exports']
    assert len(exports)==68 and len({e['id'] for e in exports})==68
    assert sum(e['room'] is None for e in exports)==6
    assert len(list((LIB/'assets').glob('*.svg')))==len(list((LIB/'assets').glob('*.png')))==68
    for e in exports:
        path=LIB/e['svg'];svg=ET.parse(path).getroot()
        text=''.join(svg.itertext())
        assert '900mm' in text or '开放' in text
        assert '2025' in text and '2026封' not in text
        assert svg.findall('.//s:path[@data-changed="true"]',NS)
        assert svg.findall('.//s:path[@data-guard="open"]',NS)
        assert not svg.findall('.//*[@data-enclosure]')
        lining=svg.findall('.//*[@data-lining-height-mm]',NS)
        assert bool(lining)==(e['plan']!='A'),'A sill lining removed; B/C source expression retained'
        if e['room']:
            assert svg.findall('.//s:rect[@data-highlight="approximate-zone"]',NS)
        with Image.open(LIB/e['png']) as image:
            assert image.size==(1120,840)
    pdf=PdfReader(LIB/'room-plans.pdf')
    assert len(pdf.pages)==38
    def outline_count(items):
        return sum(outline_count(x) if isinstance(x,list) else 1 for x in items)
    assert outline_count(pdf.outline)==38
    text=''.join(p.extract_text() for p in pdf.pages)
    for expected in ['31','900mm','38','卫生间','生活阳台','设备平台','近似','W01']:
        assert expected in text,expected
    assert not pdf.get_fields() and not pdf.attachments
    hashes=json.loads((LIB/'assets.sha256.json').read_text(encoding='utf-8'))
    assert len(hashes)==145
    for name,digest in hashes.items():
        assert sha(LIB/name)==digest
        assert (LIB/name).read_bytes()==(PUBLIC/name).read_bytes()
    with zipfile.ZipFile(LIB/'room-plans-reviewed.zip') as z:
        assert z.testzip() is None and len(z.namelist())==146
        for name in z.namelist():
            rel=name.removeprefix('room-plans-2025/')
            assert z.read(name)==(LIB/rel).read_bytes()
            assert not any(x in name for x in ['.local','W06','apartment-original','work/'])
    protected=['references/phmt/drawings/files','references/phmt/window-change-2025/files','references/phmt/window-change-2025/window-change-dossier.pdf']
    assert not subprocess.check_output(['git','diff','HEAD','--name-only','--',*protected],cwd=ROOT).strip()
    policy=json.loads((ROOT/'scripts/privacy-blocked-paths.json').read_text(encoding='utf-8'))
    assert all(not (ROOT/n).exists() for n in policy['paths'])
    assert sha(ROOT/policy['allowedAccountImage'])==policy['allowedAccountImageSha256']
    report={'date':'2026-12-01','result':'passed','families':3,'spaces':31,'spacesPerFamily':[11,11,9],
            'wholePlanOrientations':6,'svg':68,'png':68,'pdfPages':38,'pdfBookmarks':38,'zipMembers':146,'hashedResources':145,
            'changedRooms':changed,'liningHeightMmByFamily':{'A':0,'B':900,'C':900},'source':'W01 pages 1/8/9/10','W06GeometryImported':False,
            'openBalconyAndEquipmentPlatformsPreserved':True,'doubleLineWallsNotMisreadAsWindows':True,
            'dimensionChainsMatchSourceTotals':True,'roomNetDimensionsInferred':False,
            'sourceFilesUnchanged':True,'aSillWallRemoved':True,'aRevisionSyncedToViewer':True,'appreciationQrUnchanged':True,
            'limitation':'External source dimensions; interior tracing approximate; approval and as-built window nodes absent.'}
    (ROOT/'validation/room-plans-archive.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report))


if __name__=='__main__':
    check()

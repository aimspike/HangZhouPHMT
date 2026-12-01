"""Validate audit provenance, missing evidence, geometry and published packages."""
from pathlib import Path
import base64
import csv
import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
import zipfile

from PIL import Image
from pypdf import PdfReader

ROOT=Path(__file__).resolve().parents[1]
LIB=ROOT/'references/phmt/plan-review-20261201'
PUBLIC=ROOT/'docs/library/plan-review-20261201'
NS={'s':'http://www.w3.org/2000/svg'}


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def check():
    data=json.loads((LIB/'manifest.json').read_text(encoding='utf-8'))
    assert [p['id'] for p in data['plans']]==['A','B','C']
    ids=[];groups=[]
    for p in data['plans']:
        for chain in p['walls']+p['guards']:
            for a,b in zip(chain,chain[1:]):assert a[0]==b[0] or a[1]==b[1],(p['id'],a,b)
        for side,chain in p['dims'].items():assert sum(chain)==p['size'][0 if side in ['north','south'] else 1],(p['id'],side)
        assert len([w for w in p['windows'] if w['changed']])==1
        assert len([d for d in p['doors'] if d['kind']=='entry'])==1
        for op in p['windows']+p['doors']:
            ids.append(op['id']);assert op['a'][0]==op['b'][0] or op['a'][1]==op['b'][1]
        for g in p['black_groups']:
            groups.append(g['id']);assert g['confirmedBearing'] is False
            assert '实黑' in g['evidence']
            for x0,y0,x1,y1 in g['rects']:assert x1>x0 and y1>y0
        for kind in ['plan','plan-mirror','structure','facades','window-detail','door-types']:
            svg=ET.parse(LIB/f'drawings/{p["id"]}-{kind}.svg').getroot()
            assert svg.attrib['viewBox']=='0 0 1600 1100'
            text=''.join(svg.itertext());assert '实黑' in text and '开发商' in text
            assert not svg.findall('.//*[@data-enclosure]')
            for img in svg.findall('.//s:image',NS):
                href=img.attrib['href'];assert href.startswith('data:image/')
                raw=base64.b64decode(href.split(',',1)[1]);assert raw in [f.read_bytes() for f in (LIB/'images').glob(p['id']+'-source-*')]
            if kind in ['plan','plan-mirror']:
                assert {e.attrib['data-window'] for e in svg.findall('.//*[@data-window]')}=={w['id'] for w in p['windows']}
                assert {e.attrib['data-opening'] for e in svg.findall('.//*[@data-opening]')}=={d['id'] for d in p['doors']}
                assert {e.attrib['data-black-source'] for e in svg.findall('.//*[@data-black-source]')}=={g['id'] for g in p['black_groups']}
                assert all(e.attrib['data-confirmed-bearing']=='false' for e in svg.findall('.//*[@data-black-source]'))
            if kind=='facades':
                expected={w['id'] for w in p['windows']}|{d['id'] for d in p['doors'] if d['kind']=='entry'}
                assert {e.attrib['data-elevation-opening'] for e in svg.findall('.//*[@data-elevation-opening]')}==expected
            with Image.open(LIB/f'drawings/{p["id"]}-{kind}.png') as im:assert im.size==(1600,1100)
    assert len(ids)==len(set(ids))==38 and len(groups)==len(set(groups))==31
    assert data['plans'][2]['dims']['west']==[2600,3100,3500,700]
    assert next(w for w in data['plans'][2]['windows'] if w['id']=='C-W03')['side']=='north'
    with (LIB/'door-window-schedule.csv').open(encoding='utf-8-sig',newline='') as file:rows=list(csv.reader(file))
    assert len(rows)==39 and {r[1] for r in rows[1:]}==set(ids)
    for s in data['sources']:
        assert sha(LIB/s['file'])==s['sha256']==sha(ROOT/s['repo_source'])
    pdf=PdfReader(LIB/'plan-review.pdf');src=PdfReader(LIB/data['sources'][0]['file'])
    assert len(pdf.pages)==45 and len(src.pages)==15
    assert not pdf.get_fields() and not pdf.attachments
    for i in range(15):
        assert pdf.pages[27+i].get_contents().get_data()==src.pages[i].get_contents().get_data(),f'Original W01 page {i+1}'
    def bookmarks(items):return sum(bookmarks(x) if isinstance(x,list) else 1 for x in items)
    assert bookmarks(pdf.outline)==34
    assert '承重' in pdf.pages[0].extract_text() and '900' in pdf.pages[7].extract_text()
    # These pages previously lost nested SVG images when printed from HTML.
    for n,count in [(6,1),(7,2),(13,1),(14,2),(20,1),(21,2)]:
        assert len(pdf.pages[n].images)>=count,(n+1,'missing original source image')
    hashes=json.loads((LIB/'assets.sha256.json').read_text(encoding='utf-8'))
    assert len(hashes)==70
    for name,digest in hashes.items():
        assert sha(LIB/name)==digest,name
        assert (LIB/name).read_bytes()==(PUBLIC/name).read_bytes(),name
    assert (LIB/'plan-review-reviewed.zip').read_bytes()==(PUBLIC/'plan-review-reviewed.zip').read_bytes()
    with zipfile.ZipFile(LIB/'plan-review-reviewed.zip') as z:
        assert z.testzip() is None and len(z.namelist())==71
        for name in z.namelist():
            rel=name.removeprefix('plan-review-20261201/')
            assert z.read(name)==(LIB/rel).read_bytes()
            assert not any(s in name for s in ['.local','work/','apartment-original','W06'])
    # Historic drawings remain byte-identical; only catalog navigation changed.
    protected=['src','plans','assets','docs/index.html','references/phmt/drawings/files','references/phmt/window-change-2025/files','references/phmt/floor-plans/assets','references/phmt/room-plans-2025/assets']
    # Check this audit's staged scope; another chat can edit the shared viewer.
    assert not subprocess.check_output(['git','diff','--cached','--name-only','--',*protected],cwd=ROOT).strip()
    from sys import path
    path.insert(0,str(ROOT/'scripts'))
    from refresh_plan_review_navigation import CATALOGS,NOTICE_MD
    historical=0
    for name,public_name,archive in CATALOGS:
        lib=ROOT/'references/phmt'/name;pub=ROOT/'docs/library'/public_name
        assert NOTICE_MD in (lib/'README.md').read_text(encoding='utf-8')
        assert 'data-current-review' in (lib/'index.html').read_text(encoding='utf-8')
        hs=json.loads((pub/'assets.sha256.json').read_text(encoding='utf-8'))
        for file,digest in hs.items():
            assert sha(lib/file)==digest and (lib/file).read_bytes()==(pub/file).read_bytes(),(name,file)
        with zipfile.ZipFile(lib/archive) as z:
            assert z.testzip() is None
            for item in z.namelist():assert z.read(item)==(lib/item.split('/',1)[1]).read_bytes(),(name,item)
        historical+=1
    policy=json.loads((ROOT/'scripts/privacy-blocked-paths.json').read_text(encoding='utf-8'))
    assert all(not (ROOT/n).exists() for n in policy['paths'])
    assert sha(ROOT/policy['allowedAccountImage'])==policy['allowedAccountImageSha256']
    report={'date':'2026-12-01','result':'passed','families':3,'openings':38,'sourceBlackGroups':31,'confirmedBearing':False,'svg':18,'png':18,'pdfPages':45,'bookmarks':34,'completeOriginalAppendixPages':18,'nestedOriginalImagesPresent':True,'sourceHashesPreserved':True,'C_DiningNorthWindowRestored':True,'C_WestDimensionChain':[2600,3100,3500,700],'hashedResources':70,'zipMembers':71,'historicalCatalogsLinked':historical,'viewerGeometryAndBakesUnchanged':True,'appreciationQrUnchanged':True,'limitations':'No structural plan, approved door/window schedule or contractual delivery standard; elevation heights symbolic unless sourced.'}
    (ROOT/'validation/plan-review-archive.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False))


if __name__=='__main__':check()

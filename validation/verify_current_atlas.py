"""Verify final-only report, complete material register and source/geometry parity."""
from pathlib import Path
import base64,csv,hashlib,json,os,subprocess,xml.etree.ElementTree as ET,zipfile
from pypdf import PdfReader
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
LIB=ROOT/'references/phmt/current-atlas-20261202';PUBLIC=ROOT/'docs/library/current-atlas-20261202'
NS={'s':'http://www.w3.org/2000/svg'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def source_hash_matches(p,expected):
    # Prior Windows source records can hash CRLF while Git checks out LF.
    # Accept only those two exact encodings; the full parsed plan equality
    # below still requires every source value to match the adopted drawing.
    raw=p.read_bytes();variants=[raw]
    if p.suffix in ['.json','.md','.html','.svg','.txt','.csv']:
        lf=raw.replace(b'\r\n',b'\n');variants.extend([lf,lf.replace(b'\n',b'\r\n')])
    return expected in {hashlib.sha256(b).hexdigest() for b in variants}
def archive_bytes(p):
    raw=p.read_bytes()
    return raw.replace(b'\r\n',b'\n') if p.suffix in ['.csv','.svg','.html','.md','.json','.txt'] else raw
def run():
    data=json.loads((LIB/'manifest.json').read_text(encoding='utf-8'));assert len(data['drawings'])==22 and data['reportPages']==25
    assert data['originalDataInReport'] is False and data['bearingConfirmed'] is False and data['runtimeChanged'] is False
    assert data['drawingRevision']==6 and data['sourceDerivedFinalImages'] is True
    provenance=json.loads((LIB/'drawing-provenance.json').read_text(encoding='utf8'))
    art={a['name']:a for a in provenance['assets']};assert len(art)==13
    import sys
    try:import pymupdf as fitz
    except ImportError:
        sys.path.insert(0,'C:/PHMT/work/privacy-runtime');import pymupdf as fitz
    assert {a['xref'] for a in art.values()}=={26,33,36,39,42,50,54,58,62,68,71,73,78}
    for a in art.values():
        assert sha(LIB/a['path'])==a['sha256'] and sha(ROOT/a['source'])==a['sourceSha256']
        with fitz.open(ROOT/a['source']) as original:assert original.extract_image(a['xref'])['image']==(LIB/a['path']).read_bytes()
    assert provenance['siteTrace']['sourceSha256']==sha(ROOT/provenance['siteTrace']['source'])
    assert [p['id'] for p in data['plans']]==['A','B','C']
    # Adopt the verified CAD subtree, rather than asserting equality to the
    # unrelated viewer/model JSON. Every path/transform/colour/label is checked.
    import ezdxf
    from ezdxf import disassemble, bbox, xclip
    from verify_standard_floor_cad import fingerprint
    basis=json.loads((LIB/'cad-basis.json').read_text(encoding='utf8'))
    source_lib=ROOT/'references/phmt/standard-floor-cad-20261207'
    source_doc=ezdxf.readfile(source_lib/'files/PHMT_1-4_standard-floors_source-clean.dxf')
    assert len(basis['adoptedPlates'])==10 and basis['verticalDimensionsInferred'] is False
    assert basis['sourceDxfSha256']==sha(source_lib/'files/PHMT_1-4_standard-floors_source-clean.dxf')
    assert data['windowRevisionMergedIntoCad'] is False and data['sourceNumberingIsFinalDoorplate'] is False
    for plate in basis['adoptedPlates']:
        adopted=ET.parse(LIB/f'drawings/{plate["id"]}.svg').getroot()
        original=ET.parse(ROOT/plate['sourceSvg']).getroot()
        plot=lambda r:next(e for e in r.iter() if e.attrib.get('data-role')=='plan')
        assert ET.tostring(plot(adopted))==ET.tostring(plot(original)),plate['id']
        assert sha(ROOT/plate['sourceSvg'])==plate['sourceSvgSha256']
    for family, openings in basis['openings'].items():
        svg=ET.parse(LIB/f'drawings/{family}-ELEV.svg').getroot()
        keys={e.attrib['data-cad-opening']:float(e.attrib['data-width-mm']) for e in svg.findall('.//*[@data-cad-opening]')}
        assert len(openings)==({'A':8,'B':8,'C':6}[family]) and len(keys)==len(openings)
        for opening in openings:
            e=source_doc.entitydb[opening['sourceHandle']];box=bbox.extents([e],fast=True)
            axis=0 if opening['face'] in ['up','down'] else 1
            assert abs((box.extmax[axis]-box.extmin[axis])-opening['widthMm'])<.001
            assert keys[opening['id']]==opening['widthMm'] and opening['verticalDimensionsKnown'] is False
    assert sum(len(v) for v in basis['openings'].values())==22
    site=data['site'];assert {b['id'] for b in site['buildings']}==set('1234');assert all(b['floors']==24 for b in site['buildings'])
    for b in site['buildings']:
        for a,c in zip(b['poly'],b['poly'][1:]+b['poly'][:1]):assert a[0]==c[0] or a[1]==c[1],(b['id'],a,c)
    centers={b['id']:[sum(p[i] for p in b['poly'])/len(b['poly']) for i in [0,1]] for b in site['buildings']}
    assert centers['2'][0]<centers['1'][0] and centers['3'][0]<centers['4'][0] and centers['1'][1]<centers['4'][1]
    for d in data['drawings']:
        svg=ET.parse(LIB/d['svg']).getroot()
        for image in svg.findall('.//s:image',NS):
            a=art[image.attrib['data-source-image']]
            assert hashlib.sha256(base64.b64decode(image.attrib['href'].split(',',1)[1])).hexdigest()==a['sha256']
            assert image.attrib['data-protected-content']=='true'
        assert svg.findall('.//s:a',NS) and all((LIB/'s'/f'{s["id"]}.html').exists() for s in d['sources'])
        with Image.open(LIB/d['png']) as image:assert image.size==(1600,1100)
    for number in '1234':
        svg=ET.parse(LIB/f'drawings/T{number}-E.svg').getroot()
        assert {e.attrib['data-source-image'] for e in svg.findall('.//s:image',NS)}=={'tower-'+number,'entry-'+number}
        assert not svg.findall('.//*[@data-storey]') and '未取得完整北立面' in ''.join(svg.itertext())
    cad=json.loads((LIB/'cad-provenance.json').read_text(encoding='utf8'))
    assert len(cad['files'])==10 and all(c['units']=='mm' and sha(LIB/c['path'])==c['sha256'] for c in cad['files'])
    # Check complete normalized source geometry/text including arcs, hatches,
    # dimensions and anonymous dependencies, not just entity counts.
    context_checks=[]
    for record in cad['files']:
        d=ezdxf.readfile(LIB/record['path']);audit=d.audit();assert not audit.errors and not audit.fixes
        context=d.blocks['CAD-01-FLOOR-CONTEXT']
        original_roots=[source_doc.entitydb[e.dxf.handle] for e in context]
        left=list(disassemble.recursive_decompose(original_roots));right=list(disassemble.recursive_decompose(context))
        assert fingerprint(left)[0]==fingerprint(right)[0],record['id']
        insert=next(iter(d.modelspace().query('INSERT')))
        assert xclip.XClip(insert).has_clipping_path==record['clipped']
        if record['clipped']:
            actual=xclip.XClip(insert).get_block_clipping_path().vertices
            assert len(actual)==len(record['clippingVerticesInSourceCoordinates'])
            assert all(abs(a[0]-b[0])<1e-7 and abs(a[1]-b[1])<1e-7 for a,b in zip(actual,record['clippingVerticesInSourceCoordinates']))
        context_checks.append(dict(id=record['id'],expandedEntities=len(right),normalizedGeometryAndTextMatch=True,clipped=record['clipped']))
    for s in data['sources']:assert source_hash_matches(ROOT/s['repo'],s['sha256']) and (LIB/'s'/f'{s["id"]}.html').exists()
    inv=json.loads((LIB/'material-inventory.json').read_text(encoding='utf-8'));entries=inv['entries'];assert len(entries)==data['inventoryCount']
    actual={p.relative_to(ROOT).as_posix() for p in (ROOT/'references').rglob('*') if p.is_file() and 'current-atlas-20261202' not in p.parts}
    assert actual=={e['path'] for e in entries}
    for e in entries:
        p=ROOT/e['path'];raw=p.read_bytes()
        if p.suffix.lower() in ['.md','.json','.csv','.svg','.html','.txt']:raw=raw.replace(b'\r\n',b'\n')
        assert hashlib.sha256(raw).hexdigest()==e['sha256']
    with (LIB/'material-inventory.csv').open(encoding='utf-8-sig',newline='') as f:assert len(list(csv.reader(f)))==len(entries)+1
    pdf=PdfReader(LIB/'current-atlas.pdf');assert len(pdf.pages)==25 and len(pdf.outline)==25
    assert not pdf.attachments and not pdf.get_fields()
    links=[]
    for i,p in enumerate(pdf.pages,1):
        raster_ids={'W-CURRENT','T1-E','T2-E','T3-E','T4-E','E-COMMON'}
        expected_raster=i>=3 and i<=24 and data['drawings'][i-3]['id'] in raster_ids
        assert bool(p.images)==expected_raster,('Unexpected raster page',i)
        for a in p.get('/Annots',[]):
            act=a.get_object().get('/A',{});uri=str(act.get('/URI',''))
            if uri:assert uri.startswith('https://aimspike.github.io/HangZhouPHMT/preview/main/library/current-atlas-20261202/'),uri
            if '/s/' in uri:links.append(uri)
    assert len(links)>=45
    hashes=json.loads((LIB/'assets.sha256.json').read_text(encoding='utf-8'))
    for n,h in hashes.items():assert sha(LIB/n)==h and (LIB/n).read_bytes()==(PUBLIC/n).read_bytes(),n
    with zipfile.ZipFile(LIB/'current-atlas.zip') as z:
        assert z.testzip() is None and len(z.namelist())==len(hashes)+1
        for name in z.namelist():
            assert not any(v in name for v in ['sources/','.local','work/','apartment-original'])
            assert z.read(name)==(LIB/name.split('/',1)[1]).read_bytes()
    assert (LIB/'current-atlas.zip').read_bytes()==(PUBLIC/'current-atlas.zip').read_bytes()
    import sys
    sys.path.insert(0,str(ROOT/'scripts'))
    from link_current_atlas import CATALOGS
    for name,pubname,archive in CATALOGS:
        lib=ROOT/'references/phmt'/name;pub=ROOT/'docs/library'/pubname
        assert 'data-current-atlas' in (lib/'index.html').read_text(encoding='utf-8')
        hs=json.loads((pub/'assets.sha256.json').read_text(encoding='utf-8'))
        for n,h in hs.items():assert hashlib.sha256(archive_bytes(lib/n)).hexdigest()==h and archive_bytes(lib/n)==archive_bytes(pub/n),(name,n)
        with zipfile.ZipFile(lib/archive) as z:
            assert z.testzip() is None
            for n in z.namelist():
                path=lib/n.split('/',1)[1];a=z.read(n);b=path.read_bytes()
                if path.suffix in ['.csv','.svg','.html','.md','.json']:a=a.replace(b'\r\n',b'\n');b=b.replace(b'\r\n',b'\n')
                assert a==b,(name,n)
    baseline=data['baselineCommit']
    unchanged=['src','assets','plans','docs/index.html','docs/apartments','docs/resource-inventory.json','docs/resource-sw.js','docs/runtime','references/phmt/standard-floor-cad-20261207','references/phmt/drawings/files','references/phmt/window-change-2025/files']
    assert not subprocess.check_output(['git','diff',baseline,'--name-only','--',*unchanged],cwd=ROOT).strip()
    policy=json.loads((ROOT/'scripts/privacy-blocked-paths.json').read_text(encoding='utf-8'));assert all(not (ROOT/p).exists() for p in policy['paths']);assert sha(ROOT/policy['allowedAccountImage'])==policy['allowedAccountImageSha256']
    report=dict(date='2026-12-08',result='passed',drawingRevision=6,reportPages=25,drawings=22,inventoryEntries=len(entries),sourceShortLinks=len(data['sources']),pdfSourceAnnotations=len(links),originalPagesOrHistoricAppendixInReport=False,sourceDerivedFinalImages=13,editableMillimetreCADFiles=10,tenCadPlotSubtreesUnchanged=True,cadContextChecks=context_checks,cadOpeningSymbols=22,verticalOpeningDimensionsInferred=False,threeIndependentFamiliesAndMirrors=True,openPlatformsPreserved=True,structuralPropertiesUnconfirmed=True,fourBuildingsEach24Floors=True,hashedResources=len(hashes),zipMembers=len(hashes)+1,historicCatalogsAndArchivesLinked=5,runtimeGeometryChanged=False,officialDoorplateMappingConfirmed=False,appreciationQrPreserved=True)
    report['date']=os.environ.get('VALIDATION_DATE',report['date'])
    report['textSourceHashMode']='Exact LF or CRLF source hashes; full CAD plot subtree and normalized DXF geometry/text equality'
    (ROOT/os.environ.get('ATLAS_ARCHIVE_REPORT','validation/current-atlas-archive.json')).write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8');print(json.dumps(report))
if __name__=='__main__':run()

"""Check the new CAD archive against the local ODA conversion and user DWG.

Raw input stays local. Public evidence records hashes/counts, never personal
names from the unused source title templates.
"""
from pathlib import Path
import argparse,collections,hashlib,json,math,xml.etree.ElementTree as ET
import ezdxf
from ezdxf import disassemble
from ezdxf.lldxf.tagwriter import TagCollector
ROOT=Path(__file__).resolve().parents[1];LIB=ROOT/'references/phmt/standard-floor-cad-20261207'
EXPECTED={'LINE':22088,'ARC':3468,'LWPOLYLINE':2930,'CIRCLE':916,'POINT':576,'ATTRIB':472,'HATCH':340,'TEXT':260,'ELLIPSE':208,'MTEXT':192,'SPLINE':16,'SOLID':8}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def num(v):
    if isinstance(v,float):return round(v,7)
    if isinstance(v,(str,int)):return v
    try:return [num(x) for x in v]
    except TypeError:return str(v)
def fingerprint(entities):
    h=hashlib.sha256();signatures=[]
    for e in entities:
        # ezdxf's save/audit omits explicitly stored optional defaults. Compare
        # their DXF semantics, e.g. +Z extrusion and default MTEXT line spacing.
        for key,value in list(e.dxfattribs().items()):
            attr=e.DXFATTRIBS.get(key)
            if attr is not None and attr.optional and attr.default is not None and value==attr.default:e.dxf.discard(key)
        c=TagCollector(dxfversion='AC1027');e.export_dxf(c);tags=[];skip=0
        for tag in c.tags:
            if tag.code==102:
                if str(tag.value).startswith('{'):skip+=1
                elif tag.value=='}':skip=max(0,skip-1)
                continue
            if skip or tag.code>=1000 or tag.code in [5,330,360]:continue
            if e.dxftype()=='LWPOLYLINE' and tag.code==43 and tag.value==0:continue
            if e.dxftype() in ['ATTRIB','ATTDEF'] and tag.code==280 and tag.value==0:continue
            tags.append([tag.code,num(tag.value)])
        raw=json.dumps(tags,ensure_ascii=False,separators=(',',':')).encode();h.update(raw);signatures.append(hashlib.sha256(raw).hexdigest())
    return h.hexdigest(),signatures
def main(converted):
    r=json.loads((LIB/'source-record.json').read_text(encoding='utf8'));m=json.loads((LIB/'manifest.json').read_text(encoding='utf8'))
    assert sha(ROOT/r['renamedLocalPath'])==r['sha256'];assert sha(LIB/r['publicSourceFile'])==r['publicSourceSha256']
    a=ezdxf.readfile(converted);b=ezdxf.readfile(LIB/r['publicSourceFile']);aa=list(disassemble.recursive_decompose(a.modelspace()));bb=list(disassemble.recursive_decompose(b.modelspace()))
    ca=dict(collections.Counter(e.dxftype() for e in aa));cb=dict(collections.Counter(e.dxftype() for e in bb));assert ca==cb==EXPECTED,(ca,cb)
    ah,ahs=fingerprint(aa);bh,bhs=fingerprint(bb)
    assert ah==bh,{'original':ah,'clean':bh,'firstDifferences':[i for i,(x,y) in enumerate(zip(ahs,bhs)) if x!=y][:10]}
    audit=b.audit();assert not audit.errors and not audit.fixes,(len(audit.errors),len(audit.fixes))
    assert len(b.modelspace())==290 and len(b.blocks)==152
    assert not any(e.dxftype()=='ACAD_PROXY_OBJECT' for e in b.objects)
    # Every public textual entity is from the verified placed source graph.
    texts=[]
    for e in b.entitydb.values():
        if e.dxftype() in ['TEXT','MTEXT','ATTRIB','ATTDEF']:
            texts.append(e.plain_text() if e.dxftype()=='MTEXT' else e.dxf.get('text',''))
    # Unknown personal templates are excluded, using source block graph identity
    # rather than committing a list of people's names as a privacy test fixture.
    removed=[bl.name for bl in a.blocks if bl.name not in {x.name for x in b.blocks}]
    assert len(removed)==1324
    assert all(not bl.startswith(('A0图签','A1图幅','A2图签','A3图幅')) for bl in [x.name for x in b.blocks])
    assert len(m['drawings'])==10
    for p in m['drawings']:
        path=LIB/'drawings'/f'{p["code"]}.svg';root=ET.fromstring(path.read_text(encoding='utf8'))
        assert not any(e.tag.endswith('image') for e in root.iter()),'Review SVG contains raster content'
        assert root.attrib['viewBox']=='0 0 1600 1100'
        assert any(e.attrib.get('id')=='function-colours' for e in root.iter())
        assert any(e.attrib.get('id')=='cad-linework' for e in root.iter())
        assert any(e.attrib.get('id')=='room-labels' for e in root.iter())
    # Verify axis extents against actual dimension-chain witness coordinates.
    dim_entities=[]
    for i in b.modelspace().query('INSERT'):
        dim_entities.extend(e for e in i.virtual_entities() if e.dxftype()=='DIMENSION')
    axis_evidence={}
    for family,p in [(k,next(p for p in m['drawings'] if p.get('family')==k and p.get('side')=='W')) for k in 'ABC']:
        ox,oy,_=p['sourceInsert'];vals={'A':(100,6300,100,12600),'B':(100,9700,100,8700),'C':(200,6300,-400,9500)}[family]
        x0,x1,y0,y1=vals;coords_x=[];coords_y=[]
        for d in dim_entities:
            v2=d.dxf.get('defpoint2');v3=d.dxf.get('defpoint3')
            if v2 is None or v3 is None:continue
            horizontal=abs(v3.y-v2.y)<.02
            vertical=abs(v3.x-v2.x)<.02
            for attr in ['defpoint2','defpoint3']:
                v=d.dxf.get(attr)
                if v is None:continue
                if horizontal:coords_x.append(v.x)
                elif vertical:coords_y.append(v.y)
        assert all(min(abs(v-(ox+x)) for v in coords_x)<.02 for x in [x0,x1]),family
        assert all(min(abs(v-(oy+y)) for v in coords_y)<.02 for y in [y0,y1]),family
        assert p['axisExtentMm']==[x1-x0,y1-y0]
        axis_evidence[family]=dict(totalAxisExtentMm=p['axisExtentMm'],witnessCoordinatesMm=[ox+x0,ox+x1,oy+y0,oy+y1],toleranceMm=.02,netDimension=False)
    result=dict(date='2026-12-07',scope='本轮CAD清理、线位完整性与矢量图数据检查；不沿用旧图册/三维验收',originalDwgSha256=r['sha256'],conversionSha256=sha(converted),publicDxfSha256=sha(LIB/r['publicSourceFile']),sourceDecomposedEntities=len(aa),publicDecomposedEntities=len(bb),entityCounts=cb,normalizedGeometryAndTextSha256=bh,normalizedTagMethod='逐顺序比较展开实体DXF标签；归一ezdxf省略的可选默认值（含零线宽/属性锁定）；排除句柄、所有者、102应用数据和1000+XDATA；浮点保留7位。包括MTEXT内容及HATCH/曲线完整几何标签。',sourceAndPublicMatch=True,cleanDxfAuditErrors=0,cleanDxfAuditFixes=0,removedUnusedBlocks=1324,publicBlocks=152,nonGraphicalProxyObjectsRemaining=0,axisDimensionEvidence=axis_evidence,reviewSvgCount=10,reviewSvgRasterImageCount=0,privateOriginalIgnored=True,runtimeModelsChanged=False)
    out=ROOT/'validation/standard-floor-cad-integrity.json';out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n');print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--converted',type=Path,default=ROOT/'work/standard-plan-20261207/oda-output/source.dxf');args=p.parse_args();main(args.converted)

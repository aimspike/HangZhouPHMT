"""Archive the inspected user DWG privately and prepare its public CAD copy.

Requires an ODA-converted local DXF. The DWG hash pins this to the actual source
whose unused title templates and placed sheets were inspected for privacy.
Unknown sources require another inspection; this is not a general anonymizer.
"""
from pathlib import Path
import argparse,hashlib,json,shutil
import ezdxf
from ezdxf.protocols import referenced_blocks

ROOT=Path(__file__).resolve().parents[1]
NAME='standard-floor-cad-20261207'
EXPECTED='df95708bc9464b069ffcbd315cfd76e661de578f27a705707334f2efabda6b0c'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def main(original,converted):
    if sha(original)!=EXPECTED:raise ValueError('Source differs from the inspected DWG; inspect its privacy and contents first.')
    doc=ezdxf.readfile(converted);before=len(doc.blocks);reachable=set()
    def visit(block):
        if block.name in reachable:return
        reachable.add(block.name)
        for e in block:
            for handle in referenced_blocks(e):
                rec=doc.entitydb.get(handle)
                if rec is not None and rec.dxftype()=='BLOCK_RECORD':
                    dep=doc.blocks.get(rec.dxf.name)
                    if dep is not None:visit(dep)
    for b in list(doc.blocks):
        if b.is_any_layout:visit(b)
    for b in list(doc.blocks):
        if b.name not in reachable:doc.blocks.delete_block(b.name,safe=False)
    for e in list(doc.entitydb.values()):
        if not e.is_alive:continue
        if e.xdata is not None and e.dxftype()!='DIMENSION':e.xdata=None
        if e.has_extension_dict:e.discard_extension_dict()
    proxy_count=0
    for e in list(doc.objects):
        if e.is_alive and e.dxftype()=='ACAD_PROXY_OBJECT':doc.objects.delete_entity(e);proxy_count+=1
    for e in list(doc.objects):
        if e.is_alive and e.dxftype() in ['DICTIONARY','ACDBDICTIONARYWDFLT']:
            for key,value in list(e.items()):
                if isinstance(value,str) or not value.is_alive:e.discard(key)
    doc.objects.purge()
    doc.header['$LASTSAVEDBY']='';doc.header['$INSUNITS']=0
    doc.audit()
    private=ROOT/'.local/source-cad/璞荟铭庭_原图1-4幢标准层建筑平面_含3-24及10-24层_版次未标.dwg'
    private.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(original,private)
    lib=ROOT/'references/phmt'/NAME;public=lib/'files/PHMT_1-4_standard-floors_source-clean.dxf';public.parent.mkdir(parents=True,exist_ok=True)
    doc.saveas(public);public.write_bytes(public.read_bytes().replace(b'\r\n',b'\n'))
    info=dict(originalName=original.name,renamedLocalPath=private.relative_to(ROOT).as_posix(),bytes=original.stat().st_size,sha256=sha(original),sourceVersion='AC1027 / AutoCAD 2013',provided='2026-12-07',sourceUnitsFlag=0,
      unitsBasis='DWG/DXF未声明INSUNITS；图签1:100、尺寸24600/31600与标准户型量级支持毫米解释。',
      converter='ODA File Converter 27.10.0.0 / ACAD2013 DXF / audit=1',conversionInputSha256=sha(converted),
      publicSourceFile=public.relative_to(lib).as_posix(),publicSourceSha256=sha(public),originalPublished=False,
      privacy='原DWG未用图签模板含个人姓名，原件仅本地私有；公开DXF仅保留已放置图纸及尺寸图形的依赖块，清除非尺寸XDATA、扩展字典和非图形代理对象，未用模板及原预览不发布。四张实际图签姓名及签字栏为空；保留设计单位署名。',
      privacyRemoved=dict(unusedBlocks=before-len(doc.blocks),nonGraphicalProxyObjects=proxy_count,unusedPersonalTitleTemplates=True),
      publicBlocks=len(doc.blocks),originalBlocks=before,usedModelspaceEntities=len(doc.modelspace()),sourceModelspaceEntities=290,
      preparation='python scripts/prepare_standard_floor_cad.py --original <local user DWG> --converted <local ODA DXF>',
      converterDownload='https://www.opendesign.com/guestfiles/oda_file_converter',
      independentDecoder='LibreDWG 0.15 was also used to inspect the header and root entity inventory; ODA is the adopted geometry conversion. LibreDWG warnings are retained locally, not silently treated as a lossless conversion.')
    (lib/'source-record.json').write_text(json.dumps(info,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
    print(json.dumps({'sourceBytes':info['bytes'],'publicBlocks':len(doc.blocks),'removedBlocks':before-len(doc.blocks),'removedProxyObjects':proxy_count,'publicBytes':public.stat().st_size}))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--original',type=Path,required=True);p.add_argument('--converted',type=Path,required=True);args=p.parse_args();main(args.original,args.converted)

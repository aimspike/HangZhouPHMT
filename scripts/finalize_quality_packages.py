"""Publish verified quality bakes without duplicating PNGs as base64 in Git.

The byte-identical canonical PNGs remain the source of the lossless hashed
delivery packages. Browser downloads still use the existing manifest v2.
"""
from pathlib import Path
import json,hashlib,shutil,argparse
ROOT=Path(__file__).resolve().parents[1];WORK=ROOT/'work/lighting-quality-20261203/bake'
def digest(path):return hashlib.sha256(path.read_text(encoding='utf-8').encode() if path.suffix in ['.py','.json'] else path.read_bytes()).hexdigest()
records=[]
parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--families',default='a,b,c');args=parser.parse_args()
families=args.families.split(',');assert families and set(families)<=set('abc')
for family in families:
    for east in [False,True]:
        name=family+('-east' if east else '');source=WORK/name
        folder='assets/static-bake'+('' if family=='a' else '-'+family)+('-east' if east else '');destination=ROOT/folder
        data=json.loads((source/'static-lighting.json').read_text(encoding='utf-8'))
        assert data['qualityBake']['version']==2 and data['qualityBake']['authoringSha256']==digest(ROOT/'scripts/bake_quality_lighting.py')
        images={}
        def external(value):
            if isinstance(value,dict):
                if 'image' in value and 'file' in value:
                    file=value['file'];assert Path(file).name==file
                    images[file]=digest(source/file);value['image']='$png:'+folder+'/'+file
                else:
                    for child in value.values():external(child)
            elif isinstance(value,list):
                for child in value:external(child)
        external(data)
        for file,sha in images.items():
            shutil.copy2(source/file,destination/file);assert digest(destination/file)==sha
        data['imageStorage']='external-png-v1'
        data['qualityBake']['formatterPath']='scripts/finalize_quality_packages.py';data['qualityBake']['formatterSha256']=digest(Path(__file__))
        if east and family=='a':data['sharedWestPackageSha256']=digest(ROOT/'assets/static-bake/static-lighting.json')
        text=json.dumps(data,separators=(',',':'))+'\n';(destination/'static-lighting.json').write_text(text,encoding='utf-8',newline='\n')
        records.append({'name':name,'images':len(images),'rawEmbeddedMetadataBytes':(source/'static-lighting.json').stat().st_size,'canonicalMetadataBytes':len(text.encode()),'canonicalPngBytes':sum((source/file).stat().st_size for file in images),'pngBytesUnchanged':True,'pngHashes':images})
(ROOT/'validation/quality-package-format.json').write_text(json.dumps({'encoding':'external-png-v1','packages':records,'result':'passed'},indent=2)+'\n',encoding='utf-8',newline='\n')
print([(r['name'],r['rawEmbeddedMetadataBytes'],r['canonicalMetadataBytes'],r['canonicalPngBytes']) for r in records])

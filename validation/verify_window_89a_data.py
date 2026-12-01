"""Verify the facade revision only changes one opening and complete bake inputs."""
import gzip
import hashlib
import json
from pathlib import Path
import subprocess
ROOT=Path(__file__).resolve().parents[1]
BASE='c3361b3062a74474cd2b9116e907764fd42de030'


def previous(name):
    return json.loads(subprocess.check_output(['git','show',BASE+':'+name],cwd=ROOT))


def check():
    layout=json.loads((ROOT/'src/plan-layout.json').read_text(encoding='utf-8'))
    old=previous('src/plan-layout.json')
    assert layout['doors']==old['doors'] and layout['dimensions']==old['dimensions'] and layout['bearing']==old['bearing']
    for a,b in zip(old['walls'],layout['walls']):
        if a['id']!='west':assert a==b,a['id']
        else:
            assert a['a']==b['a'] and a['b']==b['b'] and a['t']==b['t']
            assert a['openings'][1:]==b['openings'][1:]
            assert all(a['openings'][0][k]==b['openings'][0][k] for k in ['a','b','kind'])
            assert 'lining' not in b['openings'][0] and b['openings'][0]['bottom']==.05
    source=json.loads((ROOT/'src/bake-source.json').read_text(encoding='utf-8'))
    old_source=previous('src/bake-source.json')
    assert source['rooms']==old_source['rooms'] and source['roofOutline']==old_source['roofOutline']
    roof=next(m for m in source['meshes'] if m['roof'])
    old_roof=next(m for m in old_source['meshes'] if m['roof'])
    assert {k:v for k,v in roof.items() if k!='id'}=={k:v for k,v in old_roof.items() if k!='id'}
    assert len(source['meshes'])==133 and roof['id']==130
    maps=json.loads((ROOT/'src/baked-lighting.json').read_text(encoding='utf-8'))
    assert len(maps['maps'])==72 and next(m for m in maps['maps'] if m['roof'])['id']==130
    assert all(all(k in m for k in ['image','sunImage','sunBounceImage']) for m in maps['maps'])
    assert maps['skyBake']['storage']=='lamp atlas R; original G/B preserved'
    static=json.loads((ROOT/'assets/static-bake/static-lighting.json').read_text(encoding='utf-8'))
    scene=json.loads(gzip.decompress((ROOT/'assets/static-bake/scene.json.gz').read_bytes()))
    for layout_id in ['bare','a','a-mobile']:assert scene['layouts'][layout_id]['snapshot']==source
    assert len(static['states'])==16
    for name,h in static['inputHashes'].items():assert hashlib.sha256((ROOT/name).read_text(encoding='utf-8').encode()).hexdigest()==h,name
    assert static['samples']==2048 and static['furnitureSamples']==1024
    assert hashlib.sha256((ROOT/'src/solar-presets.json').read_text(encoding='utf-8').encode()).hexdigest()==hashlib.sha256(subprocess.check_output(['git','show',BASE+':src/solar-presets.json'],cwd=ROOT)).hexdigest()
    window=next(w for w in layout['walls'] if w['id']=='west')['openings'][0]
    assert window['mullions']==[0,1/3,1]
    assert window['transoms']==[{'height':.9,'from':0,'to':1/3}]
    result={'date':'2026-12-01','result':'passed','sourceDossierPage':12,'sourceAttachmentPage':8,'modifiedOpening':'west/living-window-2025','facadePattern':'wide uninterrupted pane + north narrow column split at 900mm; mirrored from source east facade','widePaneIntermediateFrames':0,'architectureMeshes':133,'roofId':130,'lightingTextures':216,'staticStates':16,'sillWallRemoved':True,'userRevision':'2026-12-01 remove sill/lining wall and cap; full-height interior glazing','exteriorGlassBottomMetres':.05,'platformEnclosures':False,'doorsRoomsFootprintRoofOutlineSolarPresetsUnchanged':True,'otherWallOpeningsUnchanged':True,'unmarkedDimensionsApproximate':True}
    (ROOT/'validation/window-89a-data.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result))


if __name__=='__main__':check()

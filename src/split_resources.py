"""Publish content-addressed resources while preserving canonical bake inputs."""
from pathlib import Path
import base64,hashlib,json,re
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/runtime'
ASSETS={}
def emit(content,kind,extension):
    if isinstance(content,str):content=content.encode('utf-8')
    sha=hashlib.sha256(content).hexdigest();name=f'{kind}-{sha[:20]}.{extension}'
    OUT.mkdir(parents=True,exist_ok=True);path=OUT/name
    if not path.exists():path.write_bytes(content)
    ASSETS[name]={'bytes':len(content),'sha256':sha,'kind':kind}
    return name
def external(value,kind):
    if isinstance(value,str) and value.startswith('data:image/'):
        header,encoded=value.split(',',1);mime=header.split(';')[0][11:];extension={'jpeg':'jpg','png':'png','webp':'webp','svg+xml':'svg'}[mime]
        # Pixel identity, rather than the containing package, deduplicates all
        # shared sky / lamps / AO / PBR assets across homes and mirrors.
        return '$asset:'+emit(base64.b64decode(encoded),'image',extension)
    if isinstance(value,list):return [external(v,kind) for v in value]
    if isinstance(value,dict):return {k:external(v,kind) for k,v in value.items()}
    return value
def package(value,kind):return emit(json.dumps(external(value,kind),ensure_ascii=False,separators=(',',':')),kind,'json')
def publish(html,family='a'):
    scripts=re.findall(r'<script>(.*?)</script>',html,re.S);data={};common=[];app=None;startup=scripts[0]
    for script in scripts[1:]:
        if script.startswith("\n'use strict';\ntry {"):app=script;continue
        if script.startswith('window.HOUSE_REBUILD_MODELS='):
            first,second=script.split(';window.HOUSE_REBUILD_MATERIALS=',1);data['HOUSE_REBUILD_MODELS']=json.loads(first.split('=',1)[1]);data['HOUSE_REBUILD_MATERIALS']=json.loads(second.rstrip(';'));continue
        assignment=re.fullmatch(r'window\.(HOUSE_[A-Z_]+)=(.*);',script,re.S)
        if assignment:
            data[assignment[1]]=json.loads(assignment[2]);continue
        common.append(script.replace("prefix='house89a.settings.v1.'","prefix=window.HOUSE_STORAGE_PREFIX||'house89a.settings.v1.'"))
    if app is None:raise ValueError('Main application script missing')
    models=data.pop('HOUSE_REBUILD_MODELS')
    unused={'sideboard','pendant'}|({'study-desk'} if family=='c' else set()) if family!='a' else set()
    model_sets={lod:{name:package(entries[lod],'model-'+name+'-'+lod) for name,entries in models['models'].items() if name not in unused} for lod in ['high','mobile']}
    lighting=data['HOUSE_STATIC_LIGHTING'];furniture={}
    for lod,key in [('high','meshes'),('mobile','mobileMeshes')]:
        furniture[lod]=package(lighting['layouts']['a'].pop(key),'furniture-'+family+'-'+lod)
    # No dormant alternate LOD tables in the initial metadata.
    for layout in lighting['layouts'].values():
        layout.pop('meshes',None);layout.pop('mobileMeshes',None)
    # The first common block is the engine; all other declarations share one
    # separately cached bundle across the three apartment pages.
    manifest={'version':1,'family':family,'root':'./runtime/' if family=='a' else '../../runtime/','engine':emit(common[0],'engine','js'),'common':emit('\n'.join(common[1:]),'common','js'),'data':{key:package(value,key.lower().replace('house_','').replace('_','-')) for key,value in data.items()},'models':model_sets,'quality':models['quality'],'furniture':furniture}
    html=html[:html.index('<script>')]
    # Appreciation image is requested only when the dialog opens (native lazy).
    html=re.sub(r'(<img src=")(data:image/[^\"]+)(" alt="微信赞赏码)',lambda m:m[1]+manifest['root']+external(m[2],'image')[7:]+m[3],html)
    html=html.replace('alt="微信赞赏码','loading="lazy" alt="微信赞赏码')
    loader=(ROOT/'src/resource-loader.js').read_text(encoding='utf-8')
    app=app.replace("\n'use strict';\ntry {","\n'use strict';\n(async()=>{await window.houseResources.start("+json.dumps(manifest,ensure_ascii=False,separators=(',',':'))+");\ntry {",1)
    app+='\n})().catch(error=>window.showHouseError(error.message));\n'
    prefix="window.HOUSE_STORAGE_PREFIX=(function(){const prefix='house89a.settings.v1.';return prefix;})();"
    return html+'<script>'+startup+'</script><script>'+prefix+loader.replace('</script','<\\/script')+'</script><script>'+app+'</script></body></html>'
def finish():
    (ROOT/'docs/resource-sw.js').write_text((ROOT/'src/resource-sw.js').read_text(encoding='utf-8'),encoding='utf-8',newline='\n')
    (ROOT/'docs/resource-inventory.json').write_text(json.dumps({'version':1,'assets':ASSETS},indent=2)+'\n',encoding='utf-8',newline='\n')

"""Publish content-addressed resources while preserving canonical bake inputs."""
from pathlib import Path
import base64,hashlib,json,re,io,struct,zlib
from PIL import Image
from lighting_package import png_bytes
from initial_lighting import night_packet
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'docs/runtime'
ASSETS={}
PNG_CACHE=ROOT/'work/resource-build/png-cache'
PNG_RESULTS={}
PLANES_RESULTS={}
MAGIC=b'PHMTPK1\0'
def emit(content,kind,extension):
    if isinstance(content,str):content=content.encode('utf-8')
    sha=hashlib.sha256(content).hexdigest();name=f'{kind}-{sha[:20]}.{extension}'
    OUT.mkdir(parents=True,exist_ok=True);path=OUT/name
    if not path.exists():path.write_bytes(content)
    ASSETS[name]={'bytes':len(content),'sha256':sha,'kind':kind}
    return name

def png_transport(blob):
    """Preserve decoded channel bytes and color metadata; never grow a PNG."""
    sha=hashlib.sha256(blob).hexdigest()
    if sha in PNG_RESULTS:return PNG_RESULTS[sha]
    PNG_CACHE.mkdir(parents=True,exist_ok=True);cached=PNG_CACHE/(sha+'.png')
    if cached.exists():candidate=cached.read_bytes()
    else:
        image=Image.open(io.BytesIO(blob));image.load()
        if image.mode not in ['RGB','RGBA'] or any(k in image.info for k in ['gamma','icc_profile','srgb','transparency']):candidate=blob
        else:
            stream=io.BytesIO();image.save(stream,format='PNG',optimize=True,compress_level=9);candidate=stream.getvalue()
            check=Image.open(io.BytesIO(candidate));check.load()
            if check.mode!=image.mode or check.size!=image.size or check.tobytes()!=image.tobytes():raise ValueError('PNG channel bytes changed')
            if len(candidate)>=len(blob):candidate=blob
        cached.write_bytes(candidate)
    # A cached optimization is still checked against the canonical source.
    a,b=Image.open(io.BytesIO(blob)),Image.open(io.BytesIO(candidate))
    if a.mode!=b.mode or a.size!=b.size or a.tobytes()!=b.tobytes():raise ValueError('Cached PNG mismatch')
    if any(a.info.get(k)!=b.info.get(k) for k in ['gamma','icc_profile','srgb','transparency']):raise ValueError('Cached PNG color metadata mismatch')
    PNG_RESULTS[sha]=candidate
    return candidate

def binary_package(header,buffers,kind,compress=False):
    body=json.dumps(header,ensure_ascii=False,separators=(',',':')).encode()
    body=MAGIC+struct.pack('<I',len(body))+body+b''.join(buffers)
    # Static hosts may not gzip application/octet-stream. Model transport must
    # retain its measured size even when the server sends the file unchanged.
    if compress:body=b'PHMTZP1\0'+zlib.compress(body,9)
    return emit(body,kind,'bin')

def model_package(entries,kind):
    buffers=[];offset=0
    def walk(value):
        nonlocal offset
        if isinstance(value,list):return [walk(v) for v in value]
        if isinstance(value,dict):
            result={}
            for k,v in value.items():
                if k in ['position','normal','uv','index','ao'] and isinstance(v,str):
                    blob=base64.b64decode(v);result[k]={'$bytes':[offset,len(blob)]};offset+=len(blob);buffers.append(blob)
                else:result[k]=walk(v)
            return result
        return value
    return binary_package({'encoding':'model-bytes-v1','value':walk(entries)},buffers,kind,compress=True)

def furniture_package(records,kind):
    result={}
    for key,record in records.items():
        blob=base64.b64decode(record['indices']);values=struct.unpack('<'+'I'*(len(blob)//4),blob)
        delta=[v-(values[i-1] if i else 0) for i,v in enumerate(values)]
        packed=struct.pack('<'+'i'*len(delta),*delta)
        result[key]={**record,'indices':base64.b64encode(packed).decode()}
    return package({'encoding':'delta-int32-v1','records':result},kind)

def fallback_packages(data):
    """Small channel-specific transport packets; contained PNGs/UVs stay intact."""
    mapping={}
    groups=[('base',data['HOUSE_BAKED_LIGHTING']['maps'],['image']),
            ('west-sun',data['HOUSE_BAKED_LIGHTING']['maps'],['sunImage']),
            ('west-bounce',data['HOUSE_BAKED_LIGHTING']['maps'],['sunBounceImage']),
            ('east-sun',data['HOUSE_EAST_SOLAR']['maps'],['sunImage']),
            ('east-bounce',data['HOUSE_EAST_SOLAR']['maps'],['sunBounceImage'])]
    for channel,maps,keys in groups:
        entries={}
        for item in maps:
            for key in keys:
                name=external(item[key],'image')[7:]
                if name not in mapping:entries[name]=(OUT/name).read_bytes()
        batch=[];size=0
        def flush():
            if not batch:return
            offset=0;header=[];buffers=[]
            for name,blob in batch:
                header.append({'name':name,'offset':offset,'bytes':len(blob),'mime':'image/png'});buffers.append(blob);offset+=len(blob)
            packet=binary_package({'encoding':'image-pack-v1','images':header},buffers,'fallback-'+channel)
            for name,_ in batch:mapping[name]=packet
        for name,blob in entries.items():
            if batch and size+len(blob)>256*1024:flush();batch=[];size=0
            batch.append((name,blob));size+=len(blob)
        flush()
    return mapping
def external(value,kind):
    if isinstance(value,str) and value.startswith('$png:'):
        return '$asset:'+emit(png_transport(png_bytes(value)),'image','png')
    if isinstance(value,str) and value.startswith('data:image/'):
        header,encoded=value.split(',',1);mime=header.split(';')[0][11:];extension={'jpeg':'jpg','png':'png','webp':'webp','svg+xml':'svg'}[mime]
        # Pixel identity, rather than the containing package, deduplicates all
        # shared sky / lamps / AO / PBR assets across homes and mirrors.
        blob=base64.b64decode(encoded)
        return '$asset:'+emit(png_transport(blob) if extension=='png' else blob,'image',extension)
    if isinstance(value,list):return [external(v,kind) for v in value]
    if isinstance(value,dict):
        # Versioned, reversible byte-plane layout for authored RGB16 PNG data.
        # Keep canonical files, dimensions and every numeric sample unchanged.
        if value.get('precision')==16 and isinstance(value.get('image'),str) and value['image'].startswith('$png:'):
            blob=png_bytes(value['image']);key=hashlib.sha256(blob).hexdigest()
            if key not in PLANES_RESULTS:
                source=Image.open(io.BytesIO(blob));source.load();w,h=source.size
                assert source.mode=='RGB' and w==value['width'] and h==value['height'] and w%2==0
                pixels=source.tobytes();stride=w*3;half=w//2
                planes=bytearray(len(pixels))
                for y in range(h):
                    row=pixels[y*stride:(y+1)*stride]
                    for channel in range(3):
                        planes[y*half*3+channel:(y+1)*half*3:3]=row[channel::6]
                        planes[(y+h)*half*3+channel:(y+h+1)*half*3:3]=row[channel+3::6]
                packed=Image.frombytes('RGB',(half,h*2),bytes(planes));plane_cache=ROOT/'work/resource-build/rgb16-planes';plane_cache.mkdir(exist_ok=True,parents=True);cached=plane_cache/(key+'.png')
                if cached.exists():candidate=cached.read_bytes()
                else:stream=io.BytesIO();packed.save(stream,format='PNG',optimize=True,compress_level=9);candidate=stream.getvalue();cached.write_bytes(candidate)
                # Verify the inverse permutation against all source channels.
                checked=Image.open(io.BytesIO(candidate)).tobytes();restored=bytearray(len(pixels))
                for y in range(h):
                    for channel in range(3):
                        restored[y*stride+channel:(y+1)*stride:6]=checked[y*half*3+channel:(y+1)*half*3:3]
                        restored[y*stride+channel+3:(y+1)*stride:6]=checked[(y+h)*half*3+channel:(y+h+1)*half*3:3]
                assert restored==pixels
                original=png_transport(blob)
                PLANES_RESULTS[key]=(candidate,'rgb16-planes-v1') if len(candidate)<len(original) else (original,None)
            payload,encoding=PLANES_RESULTS[key]
            result={k:external(v,kind) for k,v in value.items() if k!='image'};result['image']='$asset:'+emit(payload,'image','png')
            if encoding:result['imageEncoding']=encoding
            return result
        return {k:external(v,kind) for k,v in value.items()}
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
        script=script.replace("prefix='house89a.settings.v1.'","prefix=window.HOUSE_STORAGE_PREFIX||'house89a.settings.v1.'")
        common.append(re.sub(r'(?:89-A|89-B|65-C)-settings\.json','PHMT-settings.json',script))
    if app is None:raise ValueError('Main application script missing')
    common.append((ROOT/'src/vendor/pako-inflate-2.1.0.min.js').read_text(encoding='utf-8'))
    models=data.pop('HOUSE_REBUILD_MODELS')
    unused={'sideboard','pendant'}|({'study-desk'} if family=='c' else set()) if family!='a' else set()
    model_sets={lod:{name:model_package(entries[lod],'model-'+name+'-'+lod) for name,entries in models['models'].items() if name not in unused} for lod in ['high','mobile']}
    lighting=data['HOUSE_STATIC_LIGHTING'];furniture={}
    lighting['initialNight']={'version':1,'layouts':{layout:{lod:'$asset:'+emit(night_packet(lighting,layout,lod),'initial-night-'+family+'-'+layout+'-'+lod,'bin') for lod in ['high','mobile']} for layout in ['a','bare']}}
    for lod,key in [('high','meshes'),('mobile','mobileMeshes')]:
        furniture[lod]=furniture_package(lighting['layouts']['a'].pop(key),'furniture-'+family+'-'+lod)
    # No dormant alternate LOD tables in the initial metadata.
    for layout in lighting['layouts'].values():
        layout.pop('meshes',None);layout.pop('mobileMeshes',None)
    # The first common block is the engine; all other declarations share one
    # separately cached bundle across the three apartment pages.
    manifest={'version':2,'family':family,'root':'./runtime/' if family=='a' else '../../runtime/','engine':emit(common[0],'engine','js'),'common':emit('\n'.join(common[1:]),'common','js'),'data':{key:package(value,key.lower().replace('house_','').replace('_','-')) for key,value in data.items()},'models':model_sets,'quality':models['quality'],'furniture':furniture,'imagePacks':package(fallback_packages(data),'fallback-index')}
    html=html[:html.index('<script>')]
    # Appreciation image is requested only when the dialog opens (native lazy).
    html=re.sub(r'(<img src=")(data:image/[^\"]+)(" alt="微信赞赏码)',lambda m:m[1]+manifest['root']+external(m[2],'image')[7:]+m[3],html)
    html=html.replace('alt="微信赞赏码','loading="lazy" alt="微信赞赏码')
    loader=(ROOT/'src/resource-loader.js').read_text(encoding='utf-8')
    # The standalone/canonical scene keeps its original loaders and bake hashes.
    old='async ensure(state){await Promise.all('
    if app.count(old)!=1:raise ValueError('Fallback transport hook missing')
    app=app.replace(old,'async ensure(state){await window.houseResources.fallback(fallbackNeeds(state));await Promise.all(',1)
    app=app.replace("\n'use strict';\ntry {","\n'use strict';\n(async()=>{await window.houseResources.start("+json.dumps(manifest,ensure_ascii=False,separators=(',',':'))+");\ntry {",1)
    app+='\n})().catch(error=>window.showHouseError(error.message));\n'
    prefix="window.HOUSE_STORAGE_PREFIX=(function(){const prefix='house89a.settings.v1.';return prefix;})();"
    return html+'<script>'+startup+'</script><script>'+prefix+loader.replace('</script','<\\/script')+'</script><script>'+app+'</script></body></html>'
def finish():
    (ROOT/'docs/resource-sw.js').write_text((ROOT/'src/resource-sw.js').read_text(encoding='utf-8'),encoding='utf-8',newline='\n')
    (ROOT/'docs/resource-inventory.json').write_text(json.dumps({'version':1,'assets':ASSETS},indent=2)+'\n',encoding='utf-8',newline='\n')

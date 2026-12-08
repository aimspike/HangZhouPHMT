"""Lossless composition of the default night state; no new light transport.

The float32 round points match static-lighting.js. Runtime validates these gains
and falls back to the authored independent bases for any other setting.
"""
from pathlib import Path
import json,hashlib,io,zlib,struct
import numpy as np
from PIL import Image
from lighting_package import png_bytes

ROOT=Path(__file__).resolve().parents[1]

def night_packet(data,layout,lod):
    entry=data['layouts'][layout];atlas=entry['mobileAtlas'] if lod=='mobile' else entry['atlas'];vertex=entry.get('mobileVertices' if lod=='mobile' else 'vertices') if layout=='a' else None
    specs=[v for sources in [atlas,vertex] if sources for k,v in sources.items() if k in ['sky','lamps','ao']]
    signature={'version':1,'imageEncoding':'rgb16-ao-planes-v1','sky':.018,'lamp':.5,'layout':layout,'lod':lod,'inputs':[hashlib.sha256(png_bytes(s['image'])).hexdigest() for s in specs]}
    key=hashlib.sha256(json.dumps(signature,sort_keys=True).encode()).hexdigest();cache=ROOT/'work/resource-build/initial-night';cache.mkdir(exist_ok=True,parents=True);path=cache/(key+'.bin')
    if path.exists():return path.read_bytes()
    def decode(spec):
        a=np.asarray(Image.open(io.BytesIO(png_bytes(spec['image']))))[::-1].astype(np.float64)
        if spec['precision']==16:a=(a[:,0::2]*256+a[:,1::2])/65535
        else:a/=255
        if spec['range']!=1:a=a*a*spec['range']
        return a.astype(np.float32)
    def combine(sources):
        return (decode(sources['sky']).astype(np.float64)*.018+decode(sources['lamps']).astype(np.float64)*.5).astype(np.float32)
    a=combine(atlas);ao=decode(atlas['ao']);q=np.floor(np.sqrt(np.clip(a.astype(np.float64)/8,0,1))*65535+.5).astype(np.uint16)
    high=np.empty((*q.shape[:2],4),dtype=np.uint8);low=high.copy();high[:,:,:3]=q>>8;low[:,:,:3]=q&255;high[:,:,3]=low[:,:,3]=np.floor(ao[:,:,0].astype(np.float64)*255+.5).astype(np.uint8)
    ao_rgb=np.repeat(high[:,:,3:4],3,axis=2);image=Image.fromarray(np.concatenate([high[:,:,:3],low[:,:,:3],ao_rgb],axis=0));out=io.BytesIO();image.save(out,format='PNG',optimize=True,compress_level=9);png=out.getvalue();values=b''
    if vertex:
        v=combine(vertex);ao=decode(vertex['ao'])[:,:,0:1].astype(np.float64);v=((v.astype(np.float64)+.004)*(.65+.35*ao)).astype('<f4');values=v.tobytes()
    header={'encoding':'initial-night-v1','imageEncoding':'rgb16-ao-planes-v1','sky':.018,'lamp':.5,'width':high.shape[1],'height':high.shape[0]*2,'atlasBytes':len(png),'vertexBytes':len(values)}
    h=json.dumps(header,separators=(',',':')).encode();payload=b'PHMTPK1\0'+struct.pack('<I',len(h))+h+png+values
    result=b'PHMTZP1\0'+zlib.compress(payload,9);path.write_bytes(result);return result

"""OIDN RTLightmap for separate HDR irradiance charts, never screenshots.

RTLightmap is optimized for HDR lightmaps and has no RT 'hdr' parameter.
Defaults to high quality. Each chart is edge padded and processed separately.
"""
import ctypes,os,sys,struct,subprocess,atexit
from pathlib import Path
import numpy as np
_handles=[]
_worker=None
def _local_denoise_hdr(values):
    if not _handles:
        folder=Path(os.environ.get('PHMT_OIDN_DIR',str(Path(__file__).resolve().parents[1]/'work/tools/oidn-2.5.0.x64.windows/bin')))
        if not (folder/'OpenImageDenoise.dll').exists():raise RuntimeError('Run scripts/setup_lightmap_denoiser.py to install the pinned full RTLightmap runtime')
        if hasattr(os,'add_dll_directory'):_handles.append(os.add_dll_directory(str(folder)))
        lib=ctypes.CDLL(str(folder/'OpenImageDenoise.dll'));P=ctypes.c_void_p;I=ctypes.c_int;S=ctypes.c_size_t;C=ctypes.c_char_p
        for name,result,args in [('oidnNewDevice',P,[I]),('oidnCommitDevice',None,[P]),('oidnNewFilter',P,[P,C]),('oidnSetSharedFilterImage',None,[P,C,P,I,S,S,S,S,S]),('oidnCommitFilter',None,[P]),('oidnExecuteFilter',None,[P]),('oidnGetDeviceError',I,[P,ctypes.POINTER(C)]),('oidnReleaseFilter',None,[P])]:
            f=getattr(lib,name);f.restype=result;f.argtypes=args
        device=lib.oidnNewDevice(1);lib.oidnCommitDevice(device);_handles.append((lib,device))
    lib,device=_handles[-1];a=np.ascontiguousarray(values,dtype=np.float32);h,w,_=a.shape
    py=max(16,(32-h+1)//2);px=max(16,(32-w+1)//2);padded=np.ascontiguousarray(np.pad(a,((py,py),(px,px),(0,0)),mode='edge'));out=np.empty_like(padded);hh,ww,_=padded.shape
    f=lib.oidnNewFilter(device,b'RTLightmap')
    for name,array in [(b'color',padded),(b'output',out)]:lib.oidnSetSharedFilterImage(f,name,array.ctypes.data,3,ww,hh,0,12,ww*12)
    lib.oidnCommitFilter(f);lib.oidnExecuteFilter(f);message=ctypes.c_char_p();error=lib.oidnGetDeviceError(device,ctypes.byref(message));lib.oidnReleaseFilter(f)
    if error:raise RuntimeError(f'RTLightmap OIDN {error}: {message.value}')
    result=out[py:py+h,px:px+w].copy()
    if not np.isfinite(result).all():raise RuntimeError('RTLightmap returned non-finite radiance')
    return np.maximum(result,0)

def _read(stream,length):
    chunks=[]
    while length:
        value=stream.read(length)
        if not value:raise RuntimeError('RTLightmap worker exited before returning its result')
        chunks.append(value);length-=len(value)
    return b''.join(chunks)

def _shutdown():
    global _worker
    if _worker is not None:
        try:_worker.stdin.close();_worker.wait(timeout=5)
        except Exception:_worker.kill()
        _worker=None

def denoise_hdr(values):
    # Blender has already loaded a reduced OIDN core with the same DLL names.
    # A persistent isolated Python process loads the complete official weights.
    # Float32 binary pipes preserve all HDR channel values, with no image codec.
    global _worker
    if _worker is None:
        executable=os.environ.get('PHMT_DENOISE_PYTHON')
        if not executable:
            import bpy
            executable=str(Path(bpy.app.binary_path).parent/f'{bpy.app.version[0]}.{bpy.app.version[1]}/python/bin/python.exe')
        if not Path(executable).is_file():raise RuntimeError('Set PHMT_DENOISE_PYTHON to an isolated Python with numpy')
        _worker=subprocess.Popen([executable,str(Path(__file__).resolve()),'--worker'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        atexit.register(_shutdown)
    a=np.ascontiguousarray(values,dtype=np.float32);h,w,c=a.shape
    if c!=3 or not np.isfinite(a).all():raise ValueError('Invalid lightmap HDR input')
    _worker.stdin.write(struct.pack('<II',h,w));_worker.stdin.write(a.tobytes());_worker.stdin.flush()
    status,length=struct.unpack('<II',_read(_worker.stdout,8));payload=_read(_worker.stdout,length)
    if status:raise RuntimeError('RTLightmap: '+payload.decode('utf-8'))
    if length!=a.nbytes:raise RuntimeError('RTLightmap worker output length mismatch')
    return np.frombuffer(payload,dtype=np.float32).reshape(h,w,3).copy()

if __name__=='__main__' and '--worker' in sys.argv:
    while header:=sys.stdin.buffer.read(8):
        if len(header)!=8:raise RuntimeError('Truncated lightmap command')
        h,w=struct.unpack('<II',header)
        try:
            if not (0<h<=4096 and 0<w<=4096):raise ValueError('Invalid chart size')
            a=np.frombuffer(_read(sys.stdin.buffer,h*w*12),dtype=np.float32).reshape(h,w,3)
            result=_local_denoise_hdr(a).astype(np.float32).tobytes();status=0
        except Exception as error:result=str(error).encode('utf-8');status=1
        sys.stdout.buffer.write(struct.pack('<II',status,len(result)));sys.stdout.buffer.write(result);sys.stdout.buffer.flush()

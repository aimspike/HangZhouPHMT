"""Install the full official OIDN lightmap weights into ignored work/tools."""
from pathlib import Path
import urllib.request,zipfile,hashlib,json
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'work/tools';OUT.mkdir(parents=True,exist_ok=True)
URL='https://github.com/RenderKit/oidn/releases/download/v2.5.0/oidn-2.5.0.x64.windows.zip'
SHA='6ae0474ef7606d68647c1e2c2842832d6af01128ee84a523d30368a91013b707'
archive=OUT/'oidn-2.5.0.x64.windows.zip'
if not archive.exists():
    with urllib.request.urlopen(URL,timeout=60) as response,archive.open('wb') as f:
        while chunk:=response.read(1024*1024):f.write(chunk)
assert archive.stat().st_size==56062809 and hashlib.sha256(archive.read_bytes()).hexdigest()==SHA,'OIDN archive integrity mismatch'
with zipfile.ZipFile(archive) as z:
    assert all((OUT/n).resolve().is_relative_to(OUT.resolve()) for n in z.namelist()),'Invalid archive path'
    z.extractall(OUT)
print(json.dumps({'version':'2.5.0','url':URL,'sha256':SHA,'path':str(OUT/'oidn-2.5.0.x64.windows/bin')}))

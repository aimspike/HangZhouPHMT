"""Keep current atlas discoverable from historic catalogs and their ZIP copies."""
from pathlib import Path
import hashlib,json,shutil,zipfile
ROOT=Path(__file__).resolve().parents[1]
HTML='<aside data-current-atlas style="margin:18px auto;padding:14px 20px;max-width:1200px;background:#e8f0e8;color:#24483c;font:15px/1.8 system-ui,sans-serif"><a href="../current-atlas-20261202/">当前平面、小区与各栋外立面图册</a> · 最终采用结果；原始出处使用简短来源链接。</aside>'
MD='**当前图册：[户型、小区与各栋外立面](../current-atlas-20261202/README.md)**：仅最终采用结果；原始出处以简短来源链接呈现。'
CATALOGS=[('drawings','phmt-drawings','phmt-drawings-redacted.zip'),('window-change-2025','window-change-2025','window-change-reviewed.zip'),('floor-plans','floor-plans','floor-plans-reviewed.zip'),('room-plans-2025','room-plans-2025','room-plans-reviewed.zip'),('plan-review-20261201','plan-review-20261201','plan-review-reviewed.zip')]
def write(p,s):p.write_text(s,encoding='utf-8',newline='\n')
NUMBER_NOTICE='<aside data-number-review style="margin:18px auto;padding:14px 20px;max-width:1200px;background:#fff2dc;color:#584321;font:15px/1.8 system-ui,sans-serif">楼号纠正：G01/P03为工程编号，旧图册不可直接用于最终门牌。当前1号楼东北用户确认，其余配准暂定。<a href="../building-number-20261202/">编号对照与原图问题记录</a>。</aside>'
def html(s):
    if 'data-current-atlas' not in s:s=s.replace('</header>','</header>'+HTML,1)
    if 'data-number-review' not in s:s=s.replace('</header>','</header>'+NUMBER_NOTICE,1)
    return s
def md(s):
    if MD in s:return s
    title,rest=s.split('\n',1);return title+'\n\n'+MD+'\n'+rest
def refresh():
    for name,pubname,archive in CATALOGS:
        lib=ROOT/'references/phmt'/name;pub=ROOT/'docs/library'/pubname
        for folder in [lib,pub]:
            for p in folder.rglob('*'):
                if p.is_file() and p.suffix in ['.csv','.json','.svg','.md','.html']:
                    raw=p.read_bytes();canonical=raw.replace(b'\r\n',b'\n')
                    if raw!=canonical:p.write_bytes(canonical)
        write(lib/'index.html',html((lib/'index.html').read_text(encoding='utf-8')));write(lib/'README.md',md((lib/'README.md').read_text(encoding='utf-8')))
        hashes=json.loads((pub/'assets.sha256.json').read_text(encoding='utf-8'));includes_zip=archive in hashes
        for n in hashes:
            if n!=archive:hashes[n]=hashlib.sha256((lib/n).read_bytes()).hexdigest()
        if not includes_zip:write(lib/'assets.sha256.json',json.dumps(hashes,ensure_ascii=False,indent=2)+'\n')
        with zipfile.ZipFile(lib/archive) as old:members=[(i,old.read(i.filename)) for i in old.infolist()]
        with zipfile.ZipFile(lib/archive,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
            for i,content in members:
                rel=i.filename.split('/',1)[1]
                content=(lib/rel).read_bytes()
                z.writestr(i,content,compress_type=zipfile.ZIP_DEFLATED)
        if includes_zip:hashes[archive]=hashlib.sha256((lib/archive).read_bytes()).hexdigest()
        text=json.dumps(hashes,ensure_ascii=False,indent=2)+'\n';write(pub/'assets.sha256.json',text)
        if (lib/'assets.sha256.json').exists():write(lib/'assets.sha256.json',text)
        for n in hashes:
            if (lib/n).exists():shutil.copyfile(lib/n,pub/n)
        for n in ['index.html','README.md',archive]:shutil.copyfile(lib/n,pub/n)
        print(name+': current atlas linked')
if __name__=='__main__':refresh()

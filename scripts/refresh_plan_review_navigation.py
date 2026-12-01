"""Add the current audit to historical catalogs without rewriting original drawings.

Keep ZIP member lists and hashes consistent; existing PDFs remain historical.
"""
from pathlib import Path
import hashlib
import json
import shutil
import zipfile

ROOT=Path(__file__).resolve().parents[1]
NOTICE_MD='**最新复审：[三户型图纸与建筑交付核对](../plan-review-20261201/README.md)**：含原件、审核平面、结构待核标记及各向立面。C餐厅北窗和2600/3100/3500/700左纵链以复审图为准；本目录原图册保留作历史对照。'
NOTICE_HTML='<aside data-current-review style="margin:18px auto;padding:16px 20px;max-width:1200px;background:#fff4dd;color:#523e23;border-left:4px solid #ad782a;font:15px/1.8 system-ui,\'Microsoft YaHei\',sans-serif"><b>最新复审：</b><a href="../plan-review-20261201/">三户型图纸、结构待核及开发商门窗核对报告</a>。C餐厅北窗与左纵链2600/3100/3500/700以复审图为准；本目录图册保留作历史对照。</aside>'
CATALOGS=[('drawings','phmt-drawings','phmt-drawings-redacted.zip'),('window-change-2025','window-change-2025','window-change-reviewed.zip'),('floor-plans','floor-plans','floor-plans-reviewed.zip'),('room-plans-2025','room-plans-2025','room-plans-reviewed.zip')]


def write(path,text):
    path.write_text(text,encoding='utf-8',newline='\n')


def audit_readme(text):
    if NOTICE_MD in text:return text
    title,rest=text.split('\n',1)
    return title+'\n\n'+NOTICE_MD+'\n'+rest


def refresh():
    for name,public_name,archive in CATALOGS:
        lib=ROOT/'references/phmt'/name;public=ROOT/'docs/library'/public_name
        text=(lib/'index.html').read_text(encoding='utf-8')
        if 'data-current-review' not in text:
            text=text.replace('</header>','</header>'+NOTICE_HTML,1)
        write(lib/'index.html',text)
        write(lib/'README.md',audit_readme((lib/'README.md').read_text(encoding='utf-8')))
        hashfile=public/'assets.sha256.json'
        hashes=json.loads(hashfile.read_text(encoding='utf-8'))
        includes_zip=archive in hashes
        for n in hashes:
            if n!=archive:hashes[n]=hashlib.sha256((lib/n).read_bytes()).hexdigest()
        # The later catalogs include the hash index inside their package.
        if not includes_zip:write(lib/'assets.sha256.json',json.dumps(hashes,ensure_ascii=False,indent=2)+'\n')
        with zipfile.ZipFile(lib/archive) as old:
            members=[(n,old.read(n.filename)) for n in old.infolist()]
        with zipfile.ZipFile(lib/archive,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as new:
            for info,original in members:
                rel=info.filename.split('/',1)[1]
                payload=(lib/rel).read_bytes() if rel in ['index.html','README.md','assets.sha256.json'] else original
                new.writestr(info,payload,compress_type=zipfile.ZIP_DEFLATED)
        if includes_zip:hashes[archive]=hashlib.sha256((lib/archive).read_bytes()).hexdigest()
        value=json.dumps(hashes,ensure_ascii=False,indent=2)+'\n'
        write(hashfile,value)
        if (lib/'assets.sha256.json').exists():write(lib/'assets.sha256.json',value)
        for n in ['index.html','README.md',archive]:shutil.copyfile(lib/n,public/n)
        print(name+': current audit linked; historical drawings and sources retained')


if __name__=='__main__':refresh()

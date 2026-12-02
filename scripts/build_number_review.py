"""Publish the numbering discrepancy record without changing archived originals."""
from pathlib import Path
from html import escape
import hashlib,json,re,shutil,zipfile
ROOT=Path(__file__).resolve().parents[1]
LIB=ROOT/'references/phmt/building-number-20261202'
PUBLIC=ROOT/'docs/library/building-number-20261202'

def inline(text):
    text=escape(text)
    text=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',text)
    text=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',text)
    return re.sub(r'`([^`]+)`',r'<code>\1</code>',text)

def build():
    lines=(LIB/'README.md').read_text(encoding='utf8').splitlines();parts=[];table=False
    for line in lines:
        if line.startswith('|'):
            if not table:parts.append('<div class="table"><table>');table=True
            if re.fullmatch(r'[| :\-]+',line):continue
            parts.append('<tr>'+''.join('<td>'+inline(c.strip())+'</td>' for c in line.strip('|').split('|'))+'</tr>');continue
        if table:parts.append('</table></div>');table=False
        if not line:continue
        level=len(line)-len(line.lstrip('#'))
        parts.append(f'<h{level}>'+inline(line[level:].strip())+f'</h{level}>' if level else '<p>'+inline(line.removeprefix('- '))+'</p>')
    html='<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>楼号核对与原总平问题记录</title><style>body{max-width:1060px;margin:25px auto;padding:18px;font:16px/1.9 "Microsoft YaHei",sans-serif;color:#243c48}h1{font-size:29px}h2{margin-top:38px;font-size:23px}a{color:#206c84;overflow-wrap:anywhere}p,code{overflow-wrap:anywhere}.table{overflow-x:auto}table{border-collapse:collapse;width:100%;min-width:600px}td{padding:12px;border-bottom:1px solid #c6d7cd}tr:first-child{background:#e7efe7;font-weight:bold}</style></head><body><nav><a href="../current-atlas-20261202/">当前图册</a> · <a href="building-number-review.zip" download>核对资料包</a> · <a href="review.json">对照数据与来源哈希</a></nav>'+''.join(parts)+'</body></html>'
    (LIB/'index.html').write_text(html,encoding='utf8',newline='\n')
    shutil.copyfile(ROOT/'src/site-environment.json',LIB/'site-environment.json')
    files=sorted(p for p in LIB.rglob('*') if p.is_file() and p.name not in ['assets.sha256.json','building-number-review.zip'])
    hashes={p.relative_to(LIB).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    (LIB/'assets.sha256.json').write_text(json.dumps(hashes,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n')
    with zipfile.ZipFile(LIB/'building-number-review.zip','w',zipfile.ZIP_DEFLATED) as z:
        for p in files+[LIB/'assets.sha256.json']:
            z.writestr(zipfile.ZipInfo('building-number-20261202/'+p.relative_to(LIB).as_posix(),(2026,12,2,0,0,0)),p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
    shutil.copytree(LIB,PUBLIC,dirs_exist_ok=True)
    print(f'Number review: {len(files)} files with source hashes, archive and public copy')

if __name__=='__main__':build()

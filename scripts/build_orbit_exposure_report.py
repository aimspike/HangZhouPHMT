"""Publish actual orbit canvases for night lights and adaptive exposure."""
from pathlib import Path
import json,shutil,hashlib
ROOT=Path(__file__).resolve().parents[1]
WORK=ROOT/'work/orbit-exposure-20261202/comparison'
OUT=ROOT/'docs/quality-report/orbit-exposure'
OUT.mkdir(exist_ok=True)
data=json.loads((WORK/'captures.json').read_text(encoding='utf-8'))
assert data['result']=='passed' and len(data['records'])==24
for item in data['records']:
    if item['version']=='after':assert item['exposure']['enabled'] and item['exposure']['settled']
    shutil.copy2(WORK/item['file'],OUT/item['file'])
(OUT/'captures.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':'))+'\n',encoding='utf-8',newline='\n')
doc='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>三维夜晚常亮与自动曝光</title><style>
body{margin:auto;max-width:1200px;padding:24px 18px;background:#f1f4ee;color:#29483c;font:15px/1.8 system-ui,"Microsoft YaHei",sans-serif}h1{line-height:1.4}a{color:#23765d}nav,.filters{display:flex;gap:12px;flex-wrap:wrap}select{padding:9px;font:inherit;color:inherit;border:1px solid #b9cbbd;background:white;border-radius:4px}.pair{display:grid;grid-template-columns:1fr 1fr;gap:16px}figure{margin:18px 0}img{display:block;width:100%;background:#d9e1d9}figcaption{font-size:13px;padding:8px;background:white}.note{background:#e0eade;padding:16px;border-radius:4px}@media(max-width:700px){.pair{grid-template-columns:1fr}h1{font-size:24px}}</style>
<nav><a href="../?decor=a">89A</a><a href="../apartments/b/?decor=a&side=east">89B镜像</a><a href="../apartments/c/?decor=a">65C</a><a href="audit-20261201/">全面效果审计</a></nav>
<h1>三维夜晚常亮与自动曝光</h1><p>2026-12-02 · 三维俯瞰也显示室内照明，并根据画面亮度平滑调整曝光。夜晚三维和室内均保持开灯，状态显示“常亮”，开关不可关闭；白天仍可手动开关。</p>
<p class="note">此前三维模式停用室内烘焙和测光，灯虽处于开状态，画面仍暗。现在三维复用已有照明/AO数据，保留室外夜景；普通三维按当前户型在屏幕中的范围测光，避免周围楼体压暗室内；整栋/小区总览按全景测光。三维与室内互切继续平滑适应。二维图保持固定曝光。既有数据只读恢复，旧夜晚关灯记录保留，当前画面按常亮显示。</p>
<p>以下24张图片为实际WebGL画布，三套户型、桌面/手机模拟、夜晚/正午各一组前后对比；朝向均为东侧镜像，家装A，修复后等待光照及曝光稳定，无后期调亮。手机/WebKit仍为模拟，非真机验收。</p>
<div class="filters"><select id="family"><option value="a">89A</option><option value="b" selected>89B</option><option value="c">65C</option></select><select id="device"><option value="pc">桌面</option><option value="mobile">手机模拟</option></select><select id="time"><option value="night">夜晚开灯</option><option value="noon">正午关灯</option></select></div>
<div class="pair"><figure><img id="before" alt="修复前三维画面"><figcaption id="beforeText"></figcaption></figure><figure><img id="after" alt="修复后三维画面"><figcaption id="afterText"></figcaption></figure></div>
<p>测光沿用32×18画面中间调统计、250ms间隔、EV域限速；三维目标亮度0.46，室内0.53。三维曝光范围按时段限制，夜晚0.30–1.55、正午0.30–1.60、晨昏0.30–2.40；切灯、时段与三维/室内互切不直接重设曝光。建筑墙线、家具、太阳方向和烘焙资产保持。</p>
<p>验证覆盖三套户型×桌面/390手机/WebKit/缺扩展回退12环境，四时段、昼间手动灯态、夜晚锁定、镜像、模式/房间切换、真实鼠标松开与逐帧EV；320竖屏/740横屏控件无遮挡、旧缓存只读恢复及小区/整栋测光另行检查。机器证据见<a href="https://github.com/aimspike/HangZhouPHMT/blob/main/validation/orbit-exposure.json">曝光与灯态</a>、<a href="https://github.com/aimspike/HangZhouPHMT/blob/main/validation/night-controls.json">控件与缓存</a>。保存/账号同步继续暂停，main测试更新，正式release未发布。</p>
<script>const records=__DATA__;function render(){for(const version of ['before','after']){const v=records.find(v=>v.version===version&&['family','device','time'].every(k=>v[k]===document.getElementById(k).value));document.getElementById(version).src='orbit-exposure/'+v.file;document.getElementById(version+'Text').textContent=(version==='before'?'修复前':'修复后')+' · 曝光 '+v.lighting.exposure.toFixed(2)+' · '+(v.exposure.enabled?'自动曝光':'固定曝光')+' · '+(v.static.enabled?'室内烘焙已启用':'三维未使用室内烘焙');}}['family','device','time'].forEach(k=>document.getElementById(k).onchange=render);render();</script></html>'''
doc=doc.replace('__DATA__',json.dumps(data['records'],ensure_ascii=False,separators=(',',':')))
page=OUT.parent/'orbit-exposure.html';page.write_text(doc,encoding='utf-8',newline='\n')
manifest={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in OUT.iterdir() if p.is_file() and p.name!='manifest.json'}
manifest['../orbit-exposure.html']=hashlib.sha256(page.read_bytes()).hexdigest()
(OUT/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8',newline='\n')
print('Published',len(data['records']),'actual canvases')

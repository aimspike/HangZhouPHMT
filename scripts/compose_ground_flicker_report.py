"""Publish actual WebGL terrain ownership diagnostics and ordinary mouse-drag views."""
from pathlib import Path
import hashlib
import json
import shutil

ROOT=Path(__file__).resolve().parents[1]
before=json.loads((ROOT/'validation/ground-flicker-before.json').read_text(encoding='utf-8'))
after=json.loads((ROOT/'validation/ground-flicker-after.json').read_text(encoding='utf-8'))
assert before['result']==after['result']=='passed'
out=ROOT/'docs/quality-report/ground-flicker'
out.mkdir(exist_ok=True)
items=[]
for device in ['pc','mobile']:
    a=next(c for c in after['cases'] if c['id']==device)
    b=next(c for c in before['cases'] if c['id']==device)
    assert a['diagnosticCamera']==b['diagnosticCamera']
    assert a['depthLeaks']==0 and b['depthLeaks']>0
    for scene in ['diagnostic','noon-actual','night-actual']:
        for stage in ['before','after']:
            src=ROOT/'work/ground-flicker'/stage/f'{device}-{scene}.webp'
            shutil.copy2(src,out/f'{stage}-{src.name}')
        items.append({'device':device,'scene':scene,'before':f'before-{device}-{scene}.webp','after':f'after-{device}-{scene}.webp'})
assets=[{'file':p.name,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(out.glob('*.webp'))]
manifest={'baselineCommit':'9d44755','beforeHTMLSHA256':before['htmlSHA256'],'afterHTMLSHA256':after['htmlSHA256'],'items':items,'assets':assets,'scope':'Actual WebGL screenshots; green is mapped ground, red is legacy platform, blue is non-overlapping outer terrain. Diagnostic materials never enter product rendering.'}
(out/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
html='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>地面闪烁修复 · 深度争夺检查</title><style>
*{box-sizing:border-box}body{margin:0;background:#eef3ef;color:#28483a;font:15px/1.85 "Microsoft YaHei",sans-serif}main{max-width:1280px;margin:auto;padding:24px 18px}h1{line-height:1.4}a{color:#26745d}nav{display:flex;flex-wrap:wrap;gap:14px;margin:20px 0}label{display:flex;gap:8px;align-items:center}select{font:inherit;min-height:42px;padding:5px;border:1px solid #c6d3c9;border-radius:5px;background:white}#views{display:grid;grid-template-columns:1fr 1fr;gap:16px}figure{margin:0;background:white;padding:10px;border-radius:8px}img{width:100%;display:block;max-height:75vh;object-fit:contain}figcaption{margin-top:8px}p{max-width:1000px}.note{font-size:13px;color:#536e61}table{border-collapse:collapse;width:100%;max-width:1000px}th,td{text-align:left;padding:8px;border-bottom:1px solid #cbd8cf}@media(max-width:650px){#views{grid-template-columns:1fr}h1{font-size:23px}main{padding:18px 12px}nav{gap:8px}}
</style><main><a href="../?decor=a">返回看房</a> · <a href="environment.html">环境展示</a><h1>小区、街道地面闪烁修复</h1><p>道路纹理地面下仍有一张2公里底板，两层只差约5厘米。远距离和较小近裁切值下，两层争夺同一个深度值；移动视角会使错误穿出的区域变化。现在环境开启时停用旧底板，外围地面由四块相邻面围住道路区域；平面或关闭环境时才使用原底板。</p><p class="note">诊断图来自实际WebGL：绿色为带纹理地面，红色为旧底板，蓝色为修复后的外围拼接地面。两张诊断图使用相同机位及裁切参数；颜色只用于验证，不进入正常产品画面。普通画面来自真实鼠标拖动后截图，昼夜曝光未改。</p><nav><label>设备<select id="device"><option value="pc">桌面</option><option value="mobile">手机模拟</option></select></label><label>画面<select id="scene"><option value="diagnostic">深度诊断</option><option value="noon-actual">正午普通画面</option><option value="night-actual">夜晚普通画面</option></select></label></nav><div id="views"></div><h2>验证结果</h2><table><tr><th>检查</th><th>结果</th></tr><tr><td>4种环境 × 36个视角</td><td>原版均复现底板穿出；修复后144帧诊断中穿出像素均为0</td></tr><tr><td>4楼号 × 3楼层 × 4种环境</td><td>地面内部无重叠，拼接边界和外围采样无空洞</td></tr><tr><td>环境关闭 / 平面 / 昼夜与鼠标拖动</td><td>单一地面切换正常；无脚本/Shader错误和外部资源依赖请求</td></tr><tr><td>建筑、烘焙与资源预算</td><td>原户型/太阳/烘焙保持；外围仅增加8三角形，纹理内存不变</td></tr></table><p class="note">Chrome桌面、手机微信UA、缺扩展回退和Windows WebKit为自动化模拟，非物理手机验收。诊断仅隔离地面深度争夺，不表示所有视角和纹理采样都没有变化。</p><p><a href="ground-flicker/manifest.json">图片与应用hash</a> · <a href="https://github.com/aimspike/HangZhouPHMT/blob/main/validation/ground-flicker-after.json">验证记录</a></p><script>const items=__ITEMS__,$=id=>document.getElementById(id);function show(){const item=items.find(i=>i.device===$('device').value&&i.scene===$('scene').value);$('views').replaceChildren();for(const [key,label]of [['before','修复前'],['after','修复后']]){const f=document.createElement('figure'),i=document.createElement('img'),c=document.createElement('figcaption');i.src='ground-flicker/'+item[key];i.alt=label+' · '+$('scene').selectedOptions[0].text;c.textContent=i.alt;f.append(i,c);$('views').append(f)}}document.querySelectorAll('select').forEach(e=>e.addEventListener('change',show));show();</script></main></html>'''
(ROOT/'docs/quality-report/ground-flicker.html').write_text(html.replace('__ITEMS__',json.dumps(items)),encoding='utf-8',newline='\n')
print(f'Ground fix report: {len(assets)} images / {len(items)} comparisons')

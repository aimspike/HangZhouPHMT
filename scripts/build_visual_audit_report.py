"""Publish actual canvases and findings from the 2026-12-01 viewer audit."""
from pathlib import Path
import json,shutil,hashlib,html
from PIL import Image
ROOT=Path(__file__).resolve().parents[1];WORK=ROOT/'work/visual-audit-20261201';OUT=ROOT/'docs/quality-report/audit-20261201';OUT.mkdir(exist_ok=True)
views=[];geometry=[]
for folder in ['a','final-b','final-c']:
    r=json.loads((WORK/folder/'audit.json').read_text(encoding='utf-8'));assert r['result']=='passed'
    geometry.extend([{k:g[k] for k in ['family','device','side','doors','furniture','roof','metrics']} for g in r['geometry']])
    for v in r['views']:
        assert v['exposure']['settled'], f'Exposure still adapting: {v["file"]}'
        shutil.copy2(WORK/folder/v['file'],OUT/v['file']);views.append(v)
before=json.loads((WORK/'baseline/audit.json').read_text(encoding='utf-8'));assert before['result']=='passed';assert all(v['exposure']['settled'] for v in before['views']);comparisons=[]
for family in ['b','c']:
    for room in ['living','dining','kitchen','bath','balcony']:
        old=next(v for v in before['views'] if v['family']==family and v['room']==room and v['time']=='noon');new=next(v for v in views if v['family']==family and v['room']==room and v['time']=='noon' and v['device']=='pc' and v['side']=='west')
        name='before-'+old['file'];shutil.copy2(WORK/'baseline'/old['file'],OUT/name);comparisons.append({'family':family,'room':room,'before':name,'after':new['file']})
for version in ['old','fixed']:
    Image.open(WORK/f'startup-{version}-slow.png').save(OUT/f'startup-{version}.webp',quality=85)
issues=[
 {'id':'AUD-01','severity':'P1','name':'下载尚未完成即显示三维启动失败','cause':'原15秒计时从文档头部开始，约58MB内嵌数据尚未到齐；后台页面也被计入。','fix':'区分下载、场景初始化和首帧阶段，下载与后台不消耗图形超时；真实错误仍明确提示。18秒分段暂停与后台恢复复现通过。','state':'已修复'},
 {'id':'AUD-02','severity':'P2','name':'B/C沙发、冰箱和阳台洗烘柜朝向错误','cause':'不同资产的局部正面分别为+Z或−Z，布置时套用了同一角度。','fix':'按各资产正面逐项校正，沙发朝向电视，冰箱与洗烘门面朝通道；镜像同步。','state':'已修复'},
 {'id':'AUD-03','severity':'P2','name':'B/C洗手台镜柜背面朝外','cause':'卫生间与阳台一体柜的靠墙面未分别处理，C出现背板挡视线。','fix':'镜面、盆口、龙头及柜门转向使用侧，背板贴墙，重新生成照明/AO/反射。','state':'已修复'},
 {'id':'AUD-04','severity':'P2','name':'B/C餐椅、书房椅朝向错误','cause':'餐椅由左右改为南北排布时未同步其局部正面角度。','fix':'两把餐椅正面朝桌心，B书房椅朝书桌，重新检查门扫掠和连续通路。','state':'已修复'},
 {'id':'AUD-05','severity':'P2','name':'B/C厨房缺龙头与灶具，油烟机为简化黑盒','cause':'复用了柜体资产，却遗漏独立五金和灶具细节。','fix':'增加封闭曲管龙头、出水嘴、双灶盘及旋钮；油烟机补齐烟管、滤网、前控制条并对准灶位。','state':'已修复'},
 {'id':'AUD-06','severity':'P2','name':'C厨房开门后挡住灶台视线','cause':'原开向通过碰撞检查，但门扇横在厨房观察方向与台面之间。','fix':'改为另一侧向厨房内贴边打开；保留门洞，门扫掠、家具与房间连通复查通过。','state':'已修复'},
 {'id':'AUD-07','severity':'P2','name':'B/C反复切层累积示意楼层线几何','cause':'重建调用group.clear，未释放旧BufferGeometry。','fix':'清除前逐项dispose，反复切层检查几何数量不持续增长。','state':'已修复'},
 {'id':'AUD-08','severity':'P2','name':'旋转后贴墙矩形发生偏移','cause':'非对称家具在转向前居中，转向后背板/把手中心发生变化。','fix':'使用旋转后的实际包围盒居中并归一到指定矩形；C沙发北移15cm，恢复卧室与阳台连续通路。','state':'已修复'},
 {'id':'AUD-09','severity':'边界','name':'改变门配置后固定光照退回兼容照明','cause':'固定烘焙针对默认门态；任意门态/自定义材质不再匹配原传输数据。','fix':'保持原兼容回退与动态反射，避免将错误的固定门态反射继续显示。该状态和固定烘焙仍有质感差别，记录为现有渲染边界。','state':'已复核，仍有差别'},
]
data={'date':'2026-12-01','scope':'实际WebGL画布；桌面与手机触控模拟，非真机微信。画面在照明/反射就绪且自适应曝光稳定后采样，截图记录实际曝光数值，无后期调亮。','issues':issues,'views':views,'geometry':geometry,'comparisons':comparisons}
(OUT/'audit-data.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')),encoding='utf-8',newline='\n')
rows=''.join(f'<tr><td>{i["id"]}<br>{i["severity"]}</td><td><strong>{i["name"]}</strong><p>{i["cause"]}</p></td><td>{i["fix"]}</td><td>{i["state"]}</td></tr>' for i in issues)
comp=''.join(f'<article><h3>{c["family"].upper()} · {c["room"]}</h3><div class="pair"><figure><img loading="lazy" src="{c["before"]}"><figcaption>修复前</figcaption></figure><figure><img loading="lazy" src="{c["after"]}"><figcaption>修复后</figcaption></figure></div></article>' for c in comparisons)
document='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>三户型效果与启动审计 · 2026-12-01</title><style>
:root{color-scheme:light}body{margin:auto;max-width:1280px;padding:28px 20px;background:#f2f3ee;color:#203b33;font:15px/1.8 system-ui,"Microsoft YaHei",sans-serif}h1{font-size:32px;line-height:1.3}h2{margin-top:42px}p{max-width:1050px}.lead{font-size:19px}a{color:#187b63}nav,.filters{display:flex;flex-wrap:wrap;gap:14px}table{border-collapse:collapse;width:100%;background:#fff}th,td{border:1px solid #d6ddd7;text-align:left;padding:12px;vertical-align:top}td p{font-size:13px;color:#5a6c61;margin:6px 0}td:first-child{min-width:72px}td:last-child{min-width:86px}.table{overflow:auto}.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}figure{margin:0}img{width:100%;display:block;border-radius:5px;background:#e3e8e1}figcaption{font-size:13px;color:#536b5e;padding:6px 0}article{margin:20px 0}select{font:inherit;padding:8px;background:#fff;border:1px solid #b6c9bd;border-radius:5px}.gallery{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}.gallery figure{border:1px solid #d4ded5;background:#fff;padding:8px}.gallery img{max-height:480px;object-fit:contain}.note{background:#e0ece4;padding:18px;border-radius:6px}.counts{font-weight:600;color:#17684f}@media(max-width:760px){.pair,.gallery{grid-template-columns:1fr}h1{font-size:25px}body{padding:20px 12px}table,tbody,tr,td{display:block}thead{display:none}tr{margin-bottom:14px;border:1px solid #d6ddd7}td{min-width:0!important;border:0;padding:8px 12px}td:first-child{font-weight:700;background:#e0ece4}td:last-child{font-weight:700;color:#17684f}}
</style><nav><a href="../../?decor=a">89A西</a><a href="../../?decor=a&side=east">89A东</a><a href="../../apartments/b/?decor=a">89B</a><a href="../../apartments/c/?decor=a">65C</a><a href="audit-data.json">审计数据JSON</a></nav>
<h1>三户型效果与启动审计</h1><p class="lead">2026-12-01 · 先修复网址打开后的启动误报，再逐户型、逐房间检查实际画面并处理发现的问题。</p>
<div class="note"><strong>审计结论：</strong>启动误报已修复；新增户型中查到的家具方向、柜背外露、餐椅朝向、厨房细节及门扇视线问题已处理并重烘焙。A原墙线和全部建筑烘焙保持。默认门态的固定照明/反射、碰撞、屋顶和漫游复查通过。任意改门态后的兼容照明仍与固定烘焙有质感差别，真机微信仍未验收。</div>
<p>所有图片来自实际WebGL画布，无后期调亮。原图/镜像、家装A、正午关灯/夜晚开灯按房间采样；清晨、黄昏和毛坯补充检查。照明/反射就绪且自适应曝光稳定后拍摄，图册逐张记录实际曝光，不能把一个亮度阈值当作美观验收。</p>
<h2>发现、原因与处理</h2><div class="table"><table><thead><tr><th>编号</th><th>问题与原因</th><th>处理与复核</th><th>状态</th></tr></thead><tbody>__ROWS__</tbody></table></div>
<h2>启动误报复现</h2><p>同一HTML在外壳后暂停传输18秒：旧版第15秒显示失败，新版保持加载提示，数据完成后正常绘制。后台16.5秒后恢复、WebGL不支持时真实报错也已检查。修复没有删掉真实错误处理。</p><div class="pair"><figure><img src="startup-old.webp"><figcaption>旧版：仍在下载就显示失败</figcaption></figure><figure><img src="startup-fixed.webp"><figcaption>修复：下载期间持续等待</figcaption></figure></div>
<h2>同机位修复前后</h2><p>桌面、家装A、正午关灯。前后均为实际自适应曝光，几何和反射改变会影响测光；没有强行后期匹配亮度。</p>__COMPARISONS__
<h2>全部审计画面</h2><div class="filters"><select id="family"><option value="">所有户型</option><option>a</option><option>b</option><option>c</option></select><select id="device"><option value="pc">桌面</option><option value="mobile">手机模拟</option></select><select id="side"><option value="west">原图 / A西</option><option value="east">镜像 / A东</option></select><select id="time"><option value="noon">正午</option><option value="night">夜晚</option><option value="morning">清晨</option><option value="dusk">黄昏</option></select><select id="layout"><option value="a">家装A</option><option value="bare">毛坯</option></select></div><p class="counts" id="count"></p><div class="gallery" id="gallery"></div>
<h2>验证范围与保留边界</h2><p>检查三类户型及东西镜像、两种装修、四时段和显式灯态；桌面、390/320手机模拟、Windows WebKit、HDR/depth/ANGLE缺失回退。逐门闭合与扫掠、家具碰撞、连续通路、屋顶覆盖、窗边/台盆接缝、瓷器高光、光照贴图gutter、实际鼠标松开与光照切换、地面深度重叠、离线单HTML和存储暂停分别验证。</p><p>最终图册236张画布，另有32张旧版基线用于10组同机位对比。B/C灯态矩阵共320种组合；三户型15个近景各间隔2秒重复截图，B/C各32次切层；4包烘焙共13320组图集边缘、850份模型拓扑及144个地面诊断视角已检查。启动检查还覆盖6.5秒图形上下文丢失后恢复，修正恢复期间诊断读取空值的问题。详细机器证据与复核范围见<a href="https://github.com/aimspike/HangZhouPHMT/blob/main/context/VISUAL_AUDIT_2026-12-01.md">仓库审计记录</a>。</p><p>房型的未标尺寸与楼内位置仍为估算；B/C900mm内衬墙按原图保留，平台/生活阳台未来封窗不采用。无窗储藏间白天关灯较暗是当前物理条件，开灯后可用，不通过抬高全屋曝光掩盖。单HTML内嵌数据约50–59MB，首次下载仍有等待成本。手机、微信UA和Windows WebKit均为浏览器模拟，真机效果尚未验收。本轮只更新main，release不发布。</p>
<script>const data=__DATA__;const ids=['family','device','side','time','layout'];const names={living:'客厅',dining:'餐厅',kitchen:'厨房',bath:'卫生间',master:'主卧',second:'次卧',balcony:'阳台',study:'书房',storage:'储藏间'};function render(){const views=data.filter(v=>ids.every(id=>!document.getElementById(id).value||v[id]===document.getElementById(id).value));document.getElementById('count').textContent=views.length+' 张实际画布';document.getElementById('gallery').innerHTML=views.map(v=>'<figure><a href="'+v.file+'" target="_blank"><img loading="lazy" src="'+v.file+'" alt="'+v.family.toUpperCase()+' '+names[v.room]+'"></a><figcaption>'+v.family.toUpperCase()+' · '+names[v.room]+'<br>曝光 '+v.exposure.exposure.toFixed(2)+' · 中位亮度 '+v.metrics.median.toFixed(2)+' · 近白像素 '+(100*v.metrics.white).toFixed(2)+'%</figcaption></figure>').join('')}ids.forEach(id=>document.getElementById(id).onchange=render);render();</script></html>'''
document=document.replace('__ROWS__',rows).replace('__COMPARISONS__',comp).replace('__DATA__',json.dumps(views,ensure_ascii=False,separators=(',',':')))
(OUT/'index.html').write_text(document,encoding='utf-8',newline='\n')
manifest={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in OUT.iterdir() if p.is_file() and p.name!='manifest.json'};(OUT/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8',newline='\n')
print('Report',len(views),'canvases',len(comparisons),'comparisons',len(manifest),'files')

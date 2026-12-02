"""Publish the B/C fit-out review using actual browser canvases and checks."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/quality-report/middle-decor'
captures = json.loads((OUT / 'captures.json').read_text(encoding='utf-8'))
checks = json.loads((ROOT / 'validation/middle-decor.json').read_text(encoding='utf-8'))
assert checks['result'] == 'passed'
names = {'plan': '家具布局总览', 'living': '客厅与通路', 'dining': '卡座餐区',
         'master': '主卧', 'second': '次卧', 'study': '书房', 'bath': '卫生间'}

def figure(file, title):
    return f'<figure><a href="{file}"><img loading="lazy" src="{file}" alt="{title}"></a><figcaption>{title}</figcaption></figure>'

body = ['''<!doctype html><html lang="zh-CN"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>89B / 65C 家装 A · 家具通路与门靠墙复核</title>
<style>*{box-sizing:border-box}body{margin:0;background:#f3f2ec;color:#263d34;font:16px/1.8 system-ui,sans-serif}main{max-width:1180px;margin:auto;padding:32px 20px 72px}h1{font-size:clamp(25px,4vw,42px);line-height:1.3}h2{font-size:27px}h3{margin-bottom:10px}a{color:#176f62}section{padding:24px 0;border-top:1px solid #ccd4cc}.tag{color:#527367;font-size:14px}.pair{display:grid;grid-template-columns:1fr 1fr;gap:15px}figure{margin:0 0 20px;background:white;border:1px solid #d3d9d1;border-radius:8px;overflow:hidden}img{display:block;width:100%;height:auto}figcaption{padding:9px 14px;font-size:14px}table{border-collapse:collapse;width:100%;background:white;font-size:15px}th,td{padding:10px 12px;text-align:left;border:1px solid #d3d9d1}.table{overflow-x:auto}summary{cursor:pointer;padding:12px;background:#e4ebe2}.note{color:#586e62;font-size:14px}.phone img{max-height:650px;width:100%;object-fit:contain;background:#dfe6e0}nav{display:flex;gap:16px;flex-wrap:wrap}@media(max-width:650px){main{padding:20px 13px}.pair{grid-template-columns:1fr}th,td{padding:8px;font-size:13px}}</style>
<main><p class="tag">2026-12-02 · main 开发测试 · 实际 WebGL 画布</p>
<h1>中间套家装 A：让家具让出通路，让门打开后靠墙</h1>
<p>按现有 89B、65C 墙线和门洞重新整理家具。餐区靠边布置、床头与柜背贴墙，逐扇检查门扇、把手、墙体和家具的开关扫掠。新布局的照明、AO 与房间反射已重新烘焙，原图方向及镜像分别验证。</p>
<p><strong>床头修订：</strong>床头靠实墙，并与卧室门打开后停靠的墙面分开。89B 主卧床头改靠东墙、次卧改靠西墙；65C 次卧改靠西墙，主卧原西墙方向保持。床头柜随床移动。朝向为原图方向，镜像整体翻转。</p>
<nav><a href="../../apartments/b/?decor=a">打开 89B</a><a href="../../apartments/c/?decor=a">打开 65C</a><a href="#b">89B 方案</a><a href="#c">65C 方案</a><a href="#doors">门的停靠</a><a href="#validation">验证范围</a></nav>
<p class="note">这里的宽度均为项目模型尺寸，不是实测或施工净尺寸；卧室局部通道仍受原户型限制。正式 release 保持原版本。</p>''']

for family, title, text in [
    ('b', '89B · 餐区靠西，客餐厅向过道通畅',
     '西墙设置卡座与 1.20 × 0.75 米餐桌，外侧两把餐椅；冰箱靠餐区东北侧，玄关下游留通道。客厅沙发靠西墙、电视柜靠东墙，小茶几偏向沙发侧。书房桌贴东墙，椅子朝桌；主卧床头靠东墙、次卧床头靠西墙，分别避开卧室门停靠的西墙和东墙，衣柜贴北侧或东北墙。'),
    ('c', '65C · 紧凑餐区，释放客厅中央',
     '北侧卡座配 1.10 × 0.65 米餐桌与一把活动椅，东墙双人沙发保留中央走道。居中茶几改为沙发南端靠墙边几。主卧保留 1.50 米双人床；次卧采用 0.90 米单人床，衣柜深度 0.50 米。两间床头均靠西侧实墙，门在东侧停靠，给入口、床侧和阳台方向留空间。卫生间台盆柜向北收拢，避开门扇。')]:
    body.append(f'<section id="{family}"><h2>{title}</h2><p>{text}</p>')
    body.append('<p class="note">前后比较采用同一相机位置、朝向、FOV 和曝光；曝光仅在比较图中冻结，网页继续使用自适应曝光。画布直接导出，无后期调亮。旧版基线 e90273c。</p>')
    for record in [r for r in captures['records'] if r['family'] == family]:
        label = names[record['room']]
        body.append(f'<h3>{label}</h3><div class="pair">' +
                    figure(record['before'], f'{label} · 调整前') +
                    figure(record['after'], f'{label} · 调整后') + '</div>')
    body.append('<h3>夜晚自动曝光与手机模拟</h3><div class="pair">' +
                figure(f'{family}-night.webp', '室内夜晚 · 强制开灯 · 自适应曝光') +
                figure(f'{family}-orbit.webp', '三维夜晚 · 开灯与自适应曝光') + '</div><div class="phone">' +
                figure(f'{family}-mobile.webp', '390 × 844 手机模拟 · 均衡画质 · 夜晚') + '</div>')
    page = '09' if family == 'b' else '10'
    body.append(f'<details><summary>核对 W01 原图第 {int(page)} 页</summary><img loading="lazy" src="../../library/plan-review-20261201/images/W01-page-{page}.png" alt="W01 原始平面及窗改立面"></details></section>')

body.append('<section id="headboards"><h2>床头贴墙与开门方向复核</h2><p>直接测量软包床头背面的模型顶点，核对实墙内表面；同时检查该墙不是门洞所在墙，也不是门打开后停靠的墙。高精度和手机两档、原图与镜像都检查，避免只凭整张床的包围框判断床头。</p><div class="table"><table><thead><tr><th>户型 / 房间</th><th>床头墙</th><th>开门停靠墙</th><th>软包背面间隙</th></tr></thead><tbody>')
for family in ('b', 'c'):
    case = next(c for c in checks['cases'] if c['spec'] == 'pc' and c['family'] == family and c['side'] == 'west')
    for h in case['headboards']:
        room = '主卧' if h['id'] == 'master-bed' else '次卧'
        side = '东' if h['headboard']['direction'][0] > 0 else '西'
        body.append(f'<tr><td>{"89B" if family == "b" else "65C"} / {room}</td><td>{side}侧实墙</td><td>{"西" if side == "东" else "东"}侧墙</td><td>{abs(h["gap"])*1000:.2f} mm</td></tr>')
body.append('</tbody></table></div><p class="note">约 0.2 mm 间隙来自模型软包曲面与量化顶点；实际包围边已贴墙。89A 原有主卧西墙、次卧东墙的床头与中间门侧分开，本轮保持。</p></section>')
if captures.get('headboardRecords'):
    body.append('<section><h2>本次床头方向修正 · 与上一轮直接比较</h2><p>基线为上一轮 d56452a，同机位、同曝光比较；床头柜随床移动，开门方案保持。</p>')
    for r in captures['headboardRecords']:
        label = ('89B' if r['family'] == 'b' else '65C') + ' · ' + names[r['room']]
        body.append(f'<h3>{label}</h3><div class="pair">'+figure(r['before'], label+' · 上轮床头与开门同侧')+figure(r['after'], label+' · 床头改贴对侧实墙')+'</div>')
    body.append('</section>')

body.append('''<section><h2>通路尺寸与使用边界</h2><div class="table"><table><thead><tr><th>位置</th><th>89B</th><th>65C</th></tr></thead><tbody>
<tr><td>餐区到主要通路</td><td>餐椅东侧约 1.35 m</td><td>餐桌至沙发约 1.17 m</td></tr>
<tr><td>客厅主要通路</td><td>茶几至电视柜约 1.12 m</td><td>茶几移至沙发旁，中央让空</td></tr>
<tr><td>主卧床北 / 南侧</td><td>南侧约 0.565 m</td><td>约 0.585 / 0.665 m</td></tr>
<tr><td>次卧床北 / 南侧</td><td>约 0.585 / 0.565 m</td><td>约 0.645 / 0.485 m</td></tr>
</tbody></table></div><p class="note">以上按可见模型包围尺寸测量；含家具正常摆放状态，不代表拉椅、柜门或抽屉全部展开后的净宽。65C 次卧南侧约 0.485 米，是紧凑户型中的局部受限通道，未将其描述成宽敞或无障碍通路。验证使用实际漫游碰撞体，并从客厅检查各房间与阳台的连通。</p></section>
<section id="doors"><h2>门打开后的停靠</h2><p>卧室、卫生间、书房与储藏门贴相邻侧墙 90° 停靠；厨房门沿门洞所在墙面展开 180°。两种中间套的入户门向外沿北墙展开 180°，避开玄关内厨房门的扫掠；这属于当前室内模型的停靠方案，公共走廊及相邻入户门缺少完整标准层节点，施工实施前仍需核对。</p>
<div class="table"><table><thead><tr><th>户型</th><th>门</th><th>打开角度</th><th>把手至停靠墙净距</th></tr></thead><tbody>''')
door_names = {'entry': '入户门', 'kitchen': '厨房', 'bath': '卫生间', 'study': '书房',
              'storage': '储藏间', 'master': '主卧', 'second': '次卧'}
for family in ('b', 'c'):
    case = next(c for c in checks['cases'] if c['spec'] == 'pc' and c['family'] == family and c['side'] == 'west')
    for d in case['hinged']:
        body.append(f'<tr><td>{"89B" if family == "b" else "65C"}</td><td>{door_names[d["id"]]}</td><td>{d["angle"]:.0f}°</td><td>{d["hardwareWallClearance"]*1000:.1f} mm</td></tr>')
body.append('''</tbody></table></div><p class="note">门扇与墙之间保留门板、把手和五金空间，不把门板塞进墙。每扇门检查 25 个开度；桌面逐对检查 625 组门态，验证无墙体、相邻门框、其他门扇和家具碰撞。关闭时逐门射线检查无漏缝。通用 A 原户型的实际导出场景逐字段保持一致。</p></section>
<section id="validation"><h2>验证与效果审计</h2>''')
body.append(f'<p>{len(checks["cases"])} 组户型 / 设备 / 朝向检查：Chrome 桌面、390 手机触屏、Windows WebKit、740 横屏缺 ANGLE / HDR / depth 扩展。两镜像、毛坯 / 家装、四时段与白天手动灯态、夜晚常亮、三维 / 室内自适应曝光、屋顶覆盖、原建筑快照和设置零写入均通过。所有截图来自真实 WebGL 画布；手机、微信 UA 和 WebKit 为软件模拟，真机未验收。</p>')
body.append('''<p>B/C 的毛坯、家装高精度与手机家具，连同镜像方向的日光和反射均重新生成。按需资源仍使用内容指纹和独立缓存；图纸墙线、门洞与建筑回退烘焙保持。任意手动门态使用兼容照明，质感与默认固定烘焙仍有差别。</p>
<p><a href="captures.json">同机位画布与曝光记录</a> · <a href="../../library/plan-review-20261201/">原图复核资料</a></p>
</section></main></html>''')
(OUT / 'index.html').write_text(''.join(body), encoding='utf-8', newline='\n')
print('Built middle-decor report')

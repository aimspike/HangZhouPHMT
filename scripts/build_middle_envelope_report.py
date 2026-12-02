"""Build the B/C facade registration report from real browser evidence."""
from pathlib import Path
import html,json,shutil,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'src'))
from building_envelope import profile
OUT=ROOT/'docs/quality-report/middle-envelope';OUT.mkdir(parents=True,exist_ok=True)
work=ROOT/'work/middle-envelope-20261202';evidence=json.loads((ROOT/'validation/middle-envelope.json').read_text());comparison=json.loads((work/'comparison.json').read_text())
assert evidence['result']==comparison['result']=='passed'
resources=[]
def copy(name):
    shutil.copyfile(work/'captures'/name,OUT/name);resources.append(name);return name
def image(name,caption):
    copy(name);return f'<figure><a href="{name}"><img loading="lazy" src="{name}" alt="{caption}"></a><figcaption>{caption}</figcaption></figure>'
def registration(family):
    data=profile(family);e=[]
    for polygon in data['common']:
        e.append('<polygon points="'+' '.join(f'{x},{z}' for x,z in polygon)+'" fill="#e1e1d9" stroke="#777" stroke-width=".025"/>')
    for u in data['units']:
        kit=data['kits'][u['family']];selected=u['id']==data['activeUnit']
        def point(p):return [u['origin'][0]+(kit['width']-p[0] if u['mirror'] else p[0]),u['origin'][1]+p[1]]
        e.append('<polygon points="'+' '.join(f'{x},{z}' for x,z in map(point,kit['slab']))+'" fill="'+('#d1e9df' if selected else '#f2eee4')+'" stroke="#486559" stroke-width=".04"/>')
        for w in kit['walls']:
            a,b=point(w['a']),point(w['b']);e.append(f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" fill="none" stroke="#5c6c65" stroke-width=".07"/>')
            axis=0 if w['a'][1]==w['b'][1] else 1
            for op in w.get('openings',[]):
                if op['kind'] not in ['window','sliding']:continue
                p=w['a'].copy();q=p.copy();p[axis]+=op['a'];q[axis]+=op['b'];p,q=point(p),point(q)
                e.append(f'<path d="M{p[0]} {p[1]}L{q[0]} {q[1]}" stroke="#1996b0" stroke-width=".13"/>')
        cx=u['origin'][0]+kit['width']/2
        label='当前 '+family.upper() if selected else ('镜像 '+family.upper() if u['family']==family else 'A 边套')
        e.append(f'<text x="{cx}" y="8.2" text-anchor="middle" font-size=".42" fill="#215644">{label}</text>')
    e.extend([f'<text x="{data["width"]/2}" y="-1.2" text-anchor="middle" font-size=".38">公共核心 / 连廊（示意）</text>',f'<path d="M0 13.2H{data["width"]}" stroke="#d48531" stroke-width=".04"/>',f'<text x="{data["width"]/2}" y="14.1" text-anchor="middle" font-size=".4">南侧对齐基线 · 中间单元 {data["kits"][family]["width"]:.2f} m</text>','<text x="0" y="-2" font-size=".4">北 ↑　窗洞为蓝色</text>'])
    return f'<svg role="img" aria-label="{family.upper()}户型与楼栋配准示意" viewBox="-1 -4.5 {data["width"]+2} 19.5">'+''.join(e)+'</svg>'
sections=[]
for family,label,page in [('b','89B',9),('c','65C',10)]:
    data=profile(family);pc=next(c for c in evidence['cases'] if c['family']==family and c['spec']=='pc');errors=[v['errorMetres'] for r in pc['registrations'] for v in r['comparisons']]
    sections.append(f'<section id="{family}"><h2>{label} · 户型与立面</h2><p>按 W01 第 {page} 页的尺寸链和窗改方案：单元宽 {data["kits"][family]["width"]:.2f} m、深 {12.5-data["units"][1]["origin"][1]:.2f} m。当前户型沿南侧定位；北侧退台、设备平台和窗洞按该户型独立生成。</p>'+registration(family)+f'<p class="note">此图是四户组合的模型配准说明；公共核心尺寸、邻户拼接和具体楼号 / 门牌关系仍为示意，不能当作完整竣工标准层施工图。</p><details><summary>查看 W01 原始第 {page} 页</summary><img class="source" loading="lazy" src="../../library/plan-review-20261201/images/W01-page-{page:02}.png" alt="W01原始第{page}页：平面与窗改立面"></details><h3>修复前后 · 同机位、同曝光</h3><p>均为 3 栋 18 层、原图方向、正午关灯、家装 A。比较图统一曝光 0.60，只用于隔离位置变化；应用继续使用自适应曝光。图片直接来自 WebGL 画布，没有后期调亮。</p><div class="pair">'+image(f'pc-{family}-before-compare.webp','修复前：通用楼体、单元居中，南侧及上下层错位')+image(f'pc-{family}-after-compare.webp','修复后：单元南侧、窗列、阳台与上下层对应')+'</div><h3>当前整栋与镜像</h3><div class="pair">'+image(f'pc-{family}-west-building.webp','整栋视角 · 原图方向')+image(f'pc-{family}-east-building.webp','整栋视角 · 镜像方向')+'</div><details><summary>查看镜像户型、手机与阳台画面</summary><div class="pair">'+image(f'pc-{family}-east-floor.webp','桌面 · 镜像户型与同层邻户')+image(f'mobile-{family}-west-floor.webp','390 宽手机模拟 · 原图户型')+image(f'mobile-{family}-east-building.webp','390 宽手机模拟 · 镜像整栋')+image(f'pc-{family}-west-balcony.webp','室内阳台 · 邻户外表面与上层楼板')+f'</div></details><p class="result">实际几何验证：窗与上下层玻璃面最大坐标差 {max(errors)*1000:.4f} mm（数值精度误差）；宽高一致。整栋仍按固定 24 层、3.00 m 模型层高显示。</p></section>')
content='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>B/C 中间套与整栋外表面配准复核</title><style>*{box-sizing:border-box}body{margin:0;background:#f5f3ec;color:#263c34;font:16px/1.7 "Microsoft YaHei",sans-serif}main{max-width:1240px;margin:auto;padding:32px 24px}h1{font-size:30px;line-height:1.3}h2{font-size:25px}h3{font-size:19px}a{color:#216d63}nav{display:flex;gap:20px;flex-wrap:wrap}.pair{display:grid;grid-template-columns:1fr 1fr;gap:16px}figure{margin:0;background:white;border:1px solid #dddcd2;border-radius:10px;overflow:hidden}img{display:block;width:100%;height:auto}figcaption{padding:10px 14px;font-size:14px}svg{display:block;width:100%;max-height:640px;background:white;border:1px solid #dddcd2;border-radius:10px}section{padding-top:24px;margin-top:28px;border-top:1px solid #c7cec5}.note{padding:15px;background:#eee5d5;border-radius:8px}.result{padding:14px;background:#ddece4;border-radius:8px}details{margin:18px 0}summary{cursor:pointer;font-weight:600;margin-bottom:12px}li{margin:6px 0}.source{max-width:1188px}table{border-collapse:collapse;width:100%;background:white}td,th{text-align:left;padding:10px;border:1px solid #d5dcd4}@media(max-width:650px){main{padding:20px 14px}.pair{grid-template-columns:1fr}h1{font-size:25px}svg{min-height:220px}td,th{padding:7px;font-size:14px}}</style><main><nav><a href="../../apartments/b/?decor=a&building=3">打开 89B</a><a href="../../apartments/c/?decor=a&building=3">打开 65C</a><a href="../../library/plan-review-20261201/">原图复审资料</a></nav><h1>B/C 中间套与整栋外表面配准复核</h1><p>2026-12-02 · main 测试版</p><p>原问题来自两处：B/C 都套在同一个通用楼体中心；外墙使用重复窗格，与实际户型的窗洞和阳台无关。现按两套独立平面建立对应外表面，当前层由真实户型接替，邻户保留，原图 / 镜像整体配准。</p><ul><li>上下层重复采用同一份墙线、开口、窗改高度和分格，不再用重复贴图代替所选楼栋的窗列。</li><li>保留 B/C 900mm 内衬墙，生活阳台 / 设备台不采用未来封窗方案。</li><li>同层邻户随剖切高度变化，整栋视角显示完整当前立面，并避开其他主楼遮挡。</li><li>连廊与核心楼板分区铺设，避免共面叠放；实例化重建释放旧实例缓冲。</li></ul>'''+''.join(sections)
counts=sum(len(v['comparisons']) for c in evidence['cases'] for v in c['registrations']);content+=f'<section><h2>验证与适用边界</h2><p>{len(evidence["cases"])} 组实际浏览器环境，完成 {counts} 次窗面几何比较：桌面、390 / 320 手机模拟、横屏缺 ANGLE / HDR / depth 扩展、Windows WebKit，覆盖 B/C 原图与镜像；桌面额外覆盖 1 / 18 / 24 层、1—4 栋反复切换及内存稳定性。无页面 / shader 错误、无外部依赖请求、无保存写入，屋顶无缺口。</p><p>室内墙线、门洞、家具和所有建筑 / AO / 日光 / 天光 / 固定反射烘焙资产未改；浏览器导出的建筑快照与已有快照一致。此次外壳是显示配准修复，未据此重新计算周边真实遮挡和全局光照。</p><p>门窗未标注细节仍为图面估算。公共核心、邻户组合与具体楼号 / 门牌的对应关系没有完整标准层施工图支持，继续标作示意。手机、微信 UA 和 WebKit 为软件模拟，不代表物理真机验收。正式 release 未发布。</p></section></main></html>'
(OUT/'index.html').write_text(content,encoding='utf-8',newline='\n')
(OUT/'evidence.json').write_text(json.dumps({'cases':len(evidence['cases']),'comparisons':counts,'comparison':comparison,'resources':resources},ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print('Built middle-envelope report:',len(resources),'actual canvas images')

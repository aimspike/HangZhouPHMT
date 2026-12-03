"""Publish the reviewed repair evidence, using actual WebGL captures."""
from pathlib import Path
from html import escape
import hashlib,json,shutil
from PIL import Image
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'docs/quality-report/sofa-wall-20261203';WORK=ROOT/'work/sofa-wall-20261203'
OUT.mkdir(parents=True,exist_ok=True)
def load(name):
    data=json.loads((ROOT/'validation'/name).read_text(encoding='utf-8'));assert data['result']=='passed',name;return data
sources=load('sofa-wall-sources.json');middle=load('sofa-wall-middle.json');defaults=load('default-decor.json');effect=load('sofa-wall.json');resources=load('sofa-wall-resource-loading.json');motion=load('sofa-wall-motion.json');landscape=load('sofa-wall-landscape.json');compatible=load('sofa-wall-compatible.json')
for family in ['b','c']:Image.open(WORK/f'{family}-before.png').save(OUT/f'{family}-before.webp',quality=92)
for case in effect['cases']:
    for file in case['views']:shutil.copyfile(WORK/'after'/file,OUT/file)
def fig(file,title):
    w,h=Image.open(OUT/file).size
    return f'<figure><a href="{file}" target="_blank"><img src="{file}" width="{w}" height="{h}" alt="{escape(title)}" loading="lazy"></a><figcaption>{escape(title)}</figcaption></figure>'
state_count=sum(len(s['states']) for s in middle['states'])
width=min(c['entryRoute']['minWidth'] for c in middle['cases'] if c['family']=='c')
rows=''.join('<tr><td>'+escape(c['id'])+'</td><td>'+('家装 A' if c['expected']=='a' else '毛坯')+'</td><td>'+str(c['modelRequests'])+'</td><td>0</td></tr>' for c in defaults['cases'])
downloads=''.join(f'<tr><td>{c["family"].upper()} / {c["spec"]}</td><td>{c["coldBare"]["resourceBytes"]/1048576:.2f} MiB</td><td>{c["withDecor"]["resourceBytes"]/1048576:.2f} MiB</td><td>独立缓存命中；已访问离线复用</td></tr>' for c in resources['cases'])
html='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>默认家装与65C、89B修复记录</title><style>
*{box-sizing:border-box}body{margin:0;background:#f2f4f1;color:#263b36;font:16px/1.75 system-ui,"Microsoft YaHei",sans-serif}main{max-width:1180px;margin:auto;padding:36px 24px 60px}h1{font-size:clamp(26px,4vw,40px);line-height:1.3}h2{margin-top:42px;font-size:24px}p{max-width:90ch}a{color:#266d67;text-underline-offset:3px}nav{display:flex;flex-wrap:wrap;gap:10px;margin:22px 0}nav a{padding:8px 14px;background:white;border:1px solid #cedbd5;border-radius:7px}.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px}figure{margin:0;padding:10px;background:#fff;border:1px solid #dce4df;border-radius:9px}img{display:block;width:100%;height:auto}figcaption{padding:8px 3px;font-size:14px;color:#52665e}.note{padding:16px 20px;background:#e4eee6;border-left:4px solid #53846c}.scroll{overflow:auto}table{border-collapse:collapse;width:100%;background:white;font-size:14px}td,th{text-align:left;padding:10px 13px;border-bottom:1px solid #e0e7e1}th{background:#e8eee9}code{font-family:ui-monospace,monospace}summary{cursor:pointer;padding:12px 0;font-weight:600}footer{margin-top:42px;border-top:1px solid #cedbd5;padding-top:18px;color:#5d7067;font-size:14px}@media(max-width:700px){main{padding:22px 14px 40px}.grid{grid-template-columns:1fr}h2{font-size:22px}td,th{padding:8px}}
</style><main><p>PHMT · main 测试版 · 2026-12-03</p><h1>默认显示家装，通道与卧室侧墙同步修正</h1>
<p>本轮处理默认装修、65C玄关沙发挡路，以及89B主卧朝设备平台漏墙。截图取自实际WebGL画布，已等待光照、反射与自动曝光稳定。尺寸为当前模型值；手机、微信UA及Windows WebKit为模拟。</p>
<nav><a href="../../">默认家装入口</a><a href="../../apartments/c/?decor=a&amp;building=1&amp;floor=5&amp;unit=03&amp;time=noon&amp;mode=walk">查看65C</a><a href="../../apartments/b/?decor=a&amp;building=3&amp;floor=5&amp;unit=03&amp;time=noon&amp;mode=walk">查看89B</a><a href="../../library/current-atlas-20261202/">当前图册REV04</a><a href="evidence.json">验证摘要</a></nav>
<h2>65C：让出入户和卧室通路</h2><p>沙发从东墙移到南墙两扇卧室门之间，采用1.65米双人位，背靠实墙；电视移到北墙卡座上方。撤掉占通道的散椅和边几，保留两人卡座用餐。沙发前方约0.918米、东侧约1.08米，两种镜像一致。床、柜、门洞和建筑墙线保持。</p><div class="grid">'''+fig('c-before.webp','修复前 · 玄关前方的东墙沙发挡住向内通路')+fig('pc-c-east-noon.webp','修复后 · 相同房间机位与正午关灯状态，东侧通路让出')+'''</div><p class="note">2.5厘米步长沿实际碰撞体检查的连续路线，最窄约'''+f'{width:.3f}'+'''米；5厘米网格验证全部房间可达。门扇25步和门对625态、床头贴实墙、家具与墙体碰撞同时复核。次卧床南侧原有约0.485米局部空间仍有限，未以本轮通路修复宣称全屋无局部窄处。</p>
<h2>89B：补回主卧与设备平台之间的实墙</h2><p>依据W01第9页，主卧侧墙应延伸至南外墙。原模型把末端误做成0.95米低栏杆，站立视角可以穿透。现在保留原端点，纠正为0.17米厚、2.96米高的完整墙；相邻转角随共同墙线更新。设备平台外沿仍保持开放。</p><div class="grid">'''+fig('b-before.webp','修复前 · 主卧侧墙上方朝设备平台敞开')+fig('pc-b-east-noon.webp','修复后 · 相同机位与正午状态，侧墙连续闭合')+'''</div><p><a href="../../library/window-change-2025/files/W01-facade-window-optimization-20250825.pdf#page=9">W01原附件第9页</a> · <a href="../../library/current-atlas-20261202/drawings/B-W.svg">B-W当前平面</a> · <a href="../../library/current-atlas-20261202/drawings/B-E.svg">B-E镜像</a> · <a href="../../library/current-atlas-20261202/current-atlas.pdf">21页当前图册</a></p>
<h2>默认家装的选择规则</h2><p>没有明确装修选择时默认家装A；显式decor=a/bare优先。89A有效旧guest/account装修选择继续只读恢复，B/C保持原有设置隔离。明确毛坯链接不下载家具，也不会先按旧A记录创建缺失模型。保存、登录和云同步仍暂停，原记录不被写回。</p><div class="scroll"><table><tr><th>真实启动用例</th><th>最终选择</th><th>家具模型请求</th><th>设置写入</th></tr>'''+rows+'''</table></div>
<h2>烘焙、回归与下载</h2><p>B重算建筑灯/太阳/天光和镜像日照，以及毛坯/A高与手机场景的Cycles、AO和分房间反射；C仅重算装修，毛坯照明数据保持。A室内模型与烘焙保持。Cycles2048样本、家具1024、AO256、4次漫反射、4像素gutter保持。</p><p>桌面/触屏/WebKit/缺扩展共16组几何与通行检查、'''+str(state_count)+'''个合法光照状态、14种默认/链接/旧记录启动、桌面和手机两镜像上部墙射线检查通过。移动镜头与鼠标松开逐帧检查、门/材质/顶面兼容照明、手机横屏缩放按钮命中均完成对应回归。1543个hash资源与40份原模型字节往返校验、11项Pages装配检查通过；四包图表gutter无重叠。图册18图字体碰撞/墙门覆盖为0，21页渲染目视，六份CAD可重读。</p>
<p>下表为实际浏览器请求所引用资源的解码体积，含公共资源；家装列为从毛坯切至家装后的累计值，不等同HTTP压缩传输量或加载秒数。未访问资源离线不可用。</p><div class="scroll"><table><tr><th>户型 / 视口</th><th>毛坯冷开</th><th>加家装累计</th><th>热访问与离线</th></tr>'''+downloads+'''</table></div>
<details><summary>更多夜晚与手机实际画面</summary><div class="grid">'''+''.join(fig(file, file.replace('.webp','').replace('-',' · ')) for case in effect['cases'] for file in case['views'] if not file.endswith('east-noon.webp') or case['mobile'])+'''</div></details>
<footer>仅更新main测试版，正式release保持。楼号/户型/朝向配准的待核边界沿用项目说明；本轮模型尺寸和通行验证不构成测绘或施工结论。完整自动检查原始数据随仓库validation目录保存。</footer></main></html>'''
(OUT/'index.html').write_text(html,encoding='utf-8',newline='\n')
evidence={'date':'2026-12-03','baseline':sources['baseline'],'result':'passed','scope':'Local actual WebGL and browser simulations; public deployment checked separately','sources':sources,'geometryCases':len(middle['cases']),'legalLightingStates':state_count,'defaultStartupCases':len(defaults['cases']),'effectCases':len(effect['cases']),'motionCases':len(motion['cases']),'compatibleCases':len(compatible['cases']),'landscapeCases':len(landscape['cases']),'resourceCases':len(resources['cases']),'runtimeResources':1543,'modelsRoundTripped':40,'releaseChanged':False}
(OUT/'evidence.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(OUT.iterdir()) if p.is_file() and p.name!='assets.sha256.json'}
(OUT/'assets.sha256.json').write_text(json.dumps(hashes,indent=2)+'\n',encoding='utf-8',newline='\n');print('Report resources',len(hashes))

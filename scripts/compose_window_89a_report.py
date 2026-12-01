"""Publish actual matched-camera WebGL captures for the 2025 89-A facade revision."""
import hashlib
import json
from pathlib import Path
from PIL import Image
from pypdf import PdfReader
import io

ROOT=Path(__file__).resolve().parents[1]
WORK=ROOT/'work/window-height'
OUT=ROOT/'docs/quality-report/window-89a'
OUT.mkdir(parents=True,exist_ok=True)
assets={}
for state in ['before','after']:
    for image in sorted((WORK/state).glob('*.png')):
        name=state+'-'+image.stem+'.webp'
        with Image.open(image) as im:
            im.convert('RGB').save(OUT/name,'WEBP',quality=94,method=6)
        assets[name]=hashlib.sha256((OUT/name).read_bytes()).hexdigest()
assert len(assets)==24
pdf=ROOT/'references/phmt/window-change-2025/window-change-dossier.pdf'
source=PdfReader(pdf).pages[11].images[2]
with Image.open(io.BytesIO(source.data)) as image:
    assert image.size==(613,445)
    image.save(OUT/'source-after-facade.webp','WEBP',quality=98,method=6)
assets['source-after-facade.webp']=hashlib.sha256((OUT/'source-after-facade.webp').read_bytes()).hexdigest()
data={'date':'2026-12-01','source':'用户指定window-change-dossier.pdf第12页，调整后立面（W01第8页）','sourcePdfSha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'sourceImage':source.name,'scope':'按用户最新要求拆除A客厅900mm窗下墙、内衬墙与木窗台，玻璃通至近地面；宽玻璃＋窄列上下分格，当前西边套镜像；阳台/设备平台不封窗','authority':'2026-12-01 explicit user revision; original PDF remains unchanged','baseline':'a293e6042129b2f7b853c53f49c864b4115a5235','capture':'Actual WebGL1 canvas, same camera position/yaw/pitch/FOV/exposure per comparison; no exposure postprocessing','camera':{'exterior':{'positionLocal':[-2.9,1.5,4.65],'yaw':-1.5707963267948966,'pitch':-.08,'fov':58},'interior':{'positionLocal':[2.35,1.5,4.65],'yaw':1.5707963267948966,'pitch':-.08,'fov':78}},'heightReview':'validation/window-height-source-review.json','windowHeadMetres':2.2,'fixedStoreyHeightMetres':3.0,'floorJoint':'flush recessed frame + 40mm interior floor return','images':assets}
(OUT/'manifest.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
html='''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>89A客厅落地窗 · 修改前后</title><style>
*{box-sizing:border-box}body{margin:0;background:#f1f5f2;color:#24434a;font-family:"Microsoft YaHei",sans-serif;line-height:1.8}header{padding:30px max(18px,calc((100% - 1380px)/2));background:#193e47;color:white}h1{font-size:29px;margin:5px 0 14px}header p{max-width:1050px;color:#dce9e8}main{max-width:1420px;margin:auto;padding:22px 20px 45px}a{color:#16737b;overflow-wrap:anywhere}.links{display:flex;gap:12px 24px;flex-wrap:wrap}.notice{border-left:4px solid #2b8580;padding:16px 20px;background:#e3eeea;margin:20px 0}.controls{display:flex;gap:20px;flex-wrap:wrap;margin:24px 0}label{display:flex;align-items:center;gap:10px;font-size:14px}select{font:inherit;padding:8px 10px;background:white;border:1px solid #b2cac3;border-radius:6px}.pair{display:grid;grid-template-columns:1fr 1fr;gap:16px}figure{margin:0;border:1px solid #ceddd8;background:white;border-radius:8px;overflow:hidden}figcaption{padding:11px 16px;font-size:14px}img{width:100%;height:520px;object-fit:contain;background:#e3eae5;display:block}p.note{font-size:13px;color:#55717a}table{border-collapse:collapse;width:100%;font-size:14px;background:white}th,td{padding:12px;border-bottom:1px solid #d8e4dd;text-align:left;vertical-align:top}th{background:#e3eee7}h2{font-size:21px;margin-top:30px}footer{font-size:12px;color:#58717a;margin-top:25px}a:focus-visible,select:focus-visible{outline:3px solid #cd923a}@media(max-width:650px){h1{font-size:25px}.pair{grid-template-columns:1fr}main{padding:17px 12px}header{padding:24px 18px}img{height:auto;max-height:700px}.controls{gap:10px}label{width:100%;justify-content:space-between}select{max-width:70%}td,th{font-size:12px;padding:9px}}
</style></head><body><header><small>PHMT / 2025 WINDOW REVISION / 2026.12.01</small><h1>89A客厅侧窗：外侧落地，内侧保留900mm衬墙</h1><p>按2025方案第8页调整客厅外窗。对比图来自实际网页，外立面可见玻璃向下延伸；室内下部仍由900mm高内衬墙遮挡。生活阳台和设备平台保留原开放围护。</p></header><main><nav class="links"><a href="../?decor=a">打开main三维看房</a><a href="../library/window-change-2025/files/W01-facade-window-optimization-20250825.pdf#page=8">查看修改方案第8页</a><a href="../plans/restored-floor-plan.svg">打开同步修正的平面图</a><a href="../library/room-plans-2025/">全房间图纸</a></nav><div class="notice">本轮只采用客厅外窗修改。生活阳台、南北设备平台不新增封窗；未把未来封窗选项作为当前模型。窗宽和窗顶沿用现有近似值，框分格、120mm衬墙厚及安装位置为建模表达，只有900mm衬墙高度由方案明确。</div><div class="controls"><label>画面<select id="device"><option value="pc">桌面1280×900</option><option value="mobile">手机390×844模拟</option></select></label><label>视角<select id="view"><option value="exterior">室外正看客厅窗</option><option value="interior">室内朝客厅窗</option></select></label><label>时段<select id="time"><option value="noon">正午关灯</option><option value="night">夜晚开灯</option></select></label></div><div class="pair"><figure><figcaption>修改前 · 900mm窗台起玻璃</figcaption><img id="before" alt="修改前实际网页画布"></figure><figure><figcaption>修改后 · 外玻璃落地，内侧900mm高衬墙</figcaption><img id="after" alt="修改后实际网页画布"></figure></div><p class="note">同一对比保持相机位置、方向、视野与时段曝光；没有后期调亮。窗外视角用于检查立面构造，室内画面反映衬墙遮挡。手机为浏览器视口与触屏模拟，非真机微信。</p><h2>此次改变与依据</h2><table><tr><th>部分</th><th>结果</th></tr><tr><td>客厅侧窗</td><td>外玻璃从近地面延至原窗顶；3列竖向框架并在衬墙顶标高处分格，作为公示效果的近似表达。</td></tr><tr><td>900mm内衬墙</td><td>室内保留实体墙，内侧饰面与窗台收口连续；外玻璃、铝框和衬墙分层，避免实体穿插。</td></tr><tr><td>其余门窗与空间</td><td>窗洞位置、宽度、房间墙线和门洞不移动；卫生间、卧室、书房、厨房沿用原窗。</td></tr><tr><td>阳台和设备平台</td><td>南北设备平台及生活阳台保持原开放围护；已有全高侧墙、阳台屋顶和顶灯保留。</td></tr><tr><td>照明</td><td>重导浏览器建筑快照，完整重算灯光、太阳、天光，以及毛坯/A双档固定照明、AO和反射。太阳时刻、方向及四时段曝光不变。</td></tr></table><footer>方案属于2025公示资料；当前按用户指定进行模型表达，不代替竣工节点。原件与派生图状态分开标注。<a href="window-89a/manifest.json">截图与来源记录</a>。</footer></main><script>
const keys=['device','view','time'];function show(){const suffix=keys.map(k=>document.getElementById(k).value).join('-');for(const state of ['before','after'])document.getElementById(state).src='window-89a/'+state+'-'+suffix+'.webp';}keys.forEach(k=>document.getElementById(k).onchange=show);show();
</script></body></html>'''
html=html.replace('89A客厅侧窗：外侧落地，内侧保留900mm衬墙','89A客厅窗：按指定PDF立面纠正分格')
html=html.replace('按2025方案第8页调整客厅外窗。对比图来自实际网页，外立面可见玻璃向下延伸；室内下部仍由900mm高内衬墙遮挡。生活阳台和设备平台保留原开放围护。','依据专题册第12页“89方边套户型”段落的调整后立面：一块宽幅通高玻璃＋一列窄窗，横档只在窄列。上一版三等分＋整宽横档已纠正。内侧900mm高衬墙与阳台/平台开放状态保留。')
html=html.replace('3列竖向框架并在衬墙顶标高处分格，作为公示效果的近似表达。','宽幅玻璃不加中间竖框或横档；窄列在约900mm标高处分上下格。宽窄约2:1按图面近似，当前西边套外侧正视为左窄右宽。')
html=html.replace('修改前 · 900mm窗台起玻璃','上版错误分格 · 三等分＋整宽横档')
html=html.replace('修改后 · 外玻璃落地，内侧900mm高衬墙','按图修正 · 宽玻璃＋窄列上下分格（镜像方向）')
html=html.replace('窗宽和窗顶沿用现有近似值，框分格、120mm衬墙厚及安装位置为建模表达，只有900mm衬墙高度由方案明确。','分格拓扑按指定立面，宽窄约2:1按图面读取。窗洞净宽、完整窗高、120mm衬墙厚及安装节点未给尺寸，仍为近似值；900mm衬墙高度按同页文字。')
html=html.replace('<a href="../library/window-change-2025/files/W01-facade-window-optimization-20250825.pdf#page=8">查看修改方案第8页</a>','<a href="../library/window-change-2025/window-change-dossier.pdf#page=12">打开指定PDF第12页</a>')
evidence='<h2>指定PDF的调整后立面与镜像对应</h2><div class="pair"><figure><img src="window-89a/source-after-facade.webp" alt="专题册第12页调整后立面原图"><figcaption>原图东边套外侧：左宽右窄，窄列上下分格。保留完整三层立面摘图。</figcaption></figure><figure><img style="transform:scaleX(-1)" src="window-89a/source-after-facade.webp" alt="原图左右镜像以对应当前西边套"><figcaption>仅左右镜像以对照当前西边套：左窄右宽。相邻卫生间小窗也换到右侧。</figcaption></figure></div>'
html=html.replace('<div class="controls">',evidence+'<div class="controls">',1)

# The latest user revision removes the former sill wall as well as its plan symbol.
import re
html=re.sub(r'<h1>.*?</h1>', '<h1>89A客厅：拆除窗下墙，改为完整落地窗</h1>', html, count=1)
html=re.sub(r'(<header>.*?</h1>)<p>.*?</p>', r'\1<p>已按最新要求拆除客厅900mm窗下墙、内衬墙和木窗台。室内下部现在可以透过玻璃看到室外；保留宽幅玻璃＋窄列上下分格，阳台与设备平台继续开放。</p>', html, count=1, flags=re.S)
html=re.sub(r'<div class="notice">.*?</div>', '<div class="notice">本次同步移除实体矮墙、木窗台、平面矮墙填色与内衬墙符号。独立SVG/PNG、8页和38页图册及下载ZIP与三维同步。当前A拆墙方案按用户最新要求更新；原始资料保留归档。未标净宽、完整窗高及安装节点沿用近似值。</div>', html, count=1)
html=html.replace('上版错误分格 · 三等分＋整宽横档','修改前 · 矮墙与木窗台遮挡玻璃下部').replace('按图修正 · 宽玻璃＋窄列上下分格（镜像方向）','修改后 · 窗下墙及窗台已拆除，完整落地玻璃')
html=re.sub(r'<tr><td>900mm内衬墙</td><td>.*?</td></tr>', '<tr><td>窗下墙和窗台</td><td>移除原900mm窗下墙、内衬墙与木窗台，玻璃通至近地面；窄列900mm横框保留。</td></tr><tr><td>图纸</td><td>A客厅及镜像均去掉矮墙符号，改为落地窗；原窗资料仍可切换对照。</td></tr>', html)
html=html.replace('室内画面反映衬墙遮挡。','室内画面可检查玻璃下部已无遮挡。')
html=html.replace('<nav class="links">','<nav class="links"><a href="../library/floor-plans/#A">打开更新的户型图册</a>')

html=html.replace('89A客厅：拆除窗下墙，改为完整落地窗','89A落地窗：窗高校准与地面衔接')
html=html.replace('修改前 · 矮墙与木窗台遮挡玻璃下部','修改前 · 旧窗高与窗边空隙').replace('修改后 · 窗下墙及窗台已拆除，完整落地玻璃','修改后 · 窗顶约2.20m，下框与地板齐平')
html=re.sub(r'(<header>.*?</h1>)<p>.*?</p>',r'\1<p>落地窗按指定立面的三层重复比例校准至窗顶约2.20m。下框嵌入地面，窗边木地板延至框内沿，封闭原4cm水平缝与约4.85cm竖向缺口。层高固定3.00m，室内净高2.80m另列。</p>',html,count=1,flags=re.S)
html=re.sub(r'<div class="notice">.*?</div>','<div class="notice">资料未直接标出标准层高及完整窗高：3.00m沿用为固定项目模型值，窗顶约2.20m来自立面比例，均不称实测或厂家尺寸。原窗下墙不恢复，阳台和设备平台不封窗。地坪回口使用同一房间材质、连续木纹UV和新照明。</div>',html,count=1)
html=html.replace('<h2>此次改变与依据</h2>','<h2>本轮尺寸与地坪修复</h2>').replace('<tr><td>窗下墙和窗台</td>', '<tr><td>窗高与地坪</td><td>窗顶约2.20m；底框顶面与地板齐平，地板延至框内侧，消除窗下透空和木地板断口。</td></tr><tr><td>层高固定</td><td>3.00m固定模型值；现有资料未标标准层高，2.80m单列为室内净高。旧层高自定义不影响渲染，原存储记录不改写。</td></tr><tr><td>窗下墙和窗台</td>')
html=html.replace('<option value="interior">室内朝客厅窗</option>','<option value="interior">室内朝客厅窗</option><option value="junction">窗框与地板近景</option>')
(ROOT/'docs/quality-report/window-89a.html').write_text(html,encoding='utf-8',newline='\n')
print(json.dumps({'images':len(assets),'report':'docs/quality-report/window-89a.html'}))

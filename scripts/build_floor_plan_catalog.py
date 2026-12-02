"""Reorganize the three archived plan families and their two window-change rounds.

No private originals or 3D geometry are read. Pixel-coordinate tracings are diagrams,
not surveyed geometry. Run normally, export PDF/PNG with export-floor-plans.cjs,
then run --finalize to hash/package/copy the complete reviewed library.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import zipfile
from link_current_atlas import md as current_atlas_readme
from refresh_plan_review_navigation import audit_readme

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / 'references/phmt/floor-plans'
PUBLIC = ROOT / 'docs/library/floor-plans'
WORK = ROOT / 'work/floor-plans'
BASE = 'https://aimspike.github.io/HangZhouPHMT/preview/main/library/'


def write(p, value):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(value, encoding='utf-8', newline='\n')


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def svg_plan(p, stage='combined', mirror=False):
    """Orthogonal trace of W01 page linework; every coordinate is a diagram pixel."""
    x0, y0, x1, y1 = p['bounds']
    scale = min(600 / (x1-x0), 650 / (y1-y0))
    left = (720-(x1-x0)*scale)/2
    top = 95
    def point(x,y):
        return (left+((x1-x) if mirror else (x-x0))*scale, top+(y-y0)*scale)
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="720" height="850" viewBox="0 0 720 850" role="img">',
           f'<title>{p["id"]}户型 · {stage} · {"镜像示意" if mirror else "W01图向"}</title>',
           '<style>text{font-family:"Microsoft YaHei","PingFang SC",sans-serif;fill:#223e49}.room{font-size:18px}.small{font-size:14px}.tag{font-size:16px;font-weight:700;fill:white}</style>',
           '<rect width="720" height="850" fill="white"/>',
           f'<text x="28" y="34" font-size="23" font-weight="700">{p["id"]} · {p["area"]}㎡ · {"镜像示意" if mirror else "W01图向"}</text>',
           '<text x="28" y="60" class="small">北向按资料上方示意 · 不按比例 · 墙厚与门宽未实测</text>',
           '<path d="M660 89V52M654 64L660 52L666 64" fill="none" stroke="#223e49" stroke-width="2"/><text x="653" y="43" class="small">N</text>']
    def line(a,b,color,width,dash=''):
        u,v=point(*a),point(*b)
        out.append(f'<path d="M{u[0]:.2f} {u[1]:.2f}L{v[0]:.2f} {v[1]:.2f}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="butt"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    for x,y,w,h,name in p['rooms']:
        a,b=point(x,y),point(x+w,y+h)
        color='#e9f3f1' if '阳台' in name else '#f4f4f0' if '平台' in name else '#f8faf9'
        out.append(f'<rect x="{min(a[0],b[0]):.2f}" y="{a[1]:.2f}" width="{abs(b[0]-a[0]):.2f}" height="{b[1]-a[1]:.2f}" fill="{color}"/>')
    for coords in p['walls']:
        for a,b in zip(coords,coords[1:]): line(a,b,'#304750',7)
    for a,b in p.get('partitions',[]): line(a,b,'#a4b3b4',2)
    for a,b in p['openings']:
        line(a,b,'white',10)
        line(a,b,'#8799a0',1,'4 4')
    for a,b in p['windows']:
        line(a,b,'white',10)
        line(a,b,'#6f9dad',3)
    # Door leaves indicate an opening, not a promised hardware configuration.
    for a,b in p['leaves']: line(a,b,'#a9b4b5',1.5)
    for x,y,w,h,name in p['rooms']:
        u,v=point(x+w/2,y+h/2)
        size='small' if '平台' in name or '储' in name else 'room'
        for i,t in enumerate(name.split('/')):
            out.append(f'<text x="{u:.2f}" y="{v+i*18:.2f}" class="{size}" text-anchor="middle">{t}</text>')
    # All three stages retain the source position; stage describes the evidence.
    for a,b in [p['change']]:
        if p['id']=='A' and stage!='original':
            line(a,b,'white',12)
            for offset in [-2.2,0,2.2]:
                aa=(a[0]+(offset if a[0]==b[0] else 0),a[1]+(offset if a[1]==b[1] else 0))
                bb=(b[0]+(offset if a[0]==b[0] else 0),b[1]+(offset if a[1]==b[1] else 0))
                line(aa,bb,'#df892c',1.2)
        else:line(a,b,'#df892c' if stage!='original' else '#6f9dad',7)
    if stage=='combined':
        for a,b in p['balcony']: line(a,b,'#167d80',7,'14 8')
        for a,b in p['equipment']: line(a,b,'#8b66b0',7,'4 7')
    for key,seg,color in [('1',p['change'],'#bc6a16')]+([('2',p['balcony'][0],'#167d80'),('3',p['equipment'][0],'#8b66b0')] if stage=='combined' else []):
        a,b=seg
        u,v=point((a[0]+b[0])/2,(a[1]+b[1])/2)
        if a[0]==b[0]: u+=22 if u>360 else -22
        else: v+=(-22 if key=='1' else 22)
        out.append(f'<circle cx="{u:.2f}" cy="{v:.2f}" r="14" fill="{color}"/><text x="{u:.2f}" y="{v+5:.2f}" text-anchor="middle" class="tag">{key}</text>')
    label={'original':'① 原方案：900mm高窗台窗','notice':'① 2025公示：外窗向下扩展；内侧仍设900mm高内衬墙','combined':'① 2025外窗　② 2026生活阳台　③ 2026南侧设备平台'}[stage]
    if p['id']=='A' and stage!='original': label='① 当前：落地窗顶约2200mm，下框齐地；层高固定3000mm模型值'
    out += [f'<text x="28" y="795" class="small">{label}</text>',
            '<text x="28" y="819" class="small">②③仅标正面范围，侧向收口见W06；是否同时实施待确认。</text>',
            f'<text x="28" y="841" class="small">依据 W01 第{p["notice_page"]}页 / W06 第{p["scope_page"]}页；门洞仅作位置示意。</text>','</svg>']
    return ''.join(out)


def build():
    data=json.loads((LIB/'plans.json').read_text(encoding='utf-8'))
    sources=[]
    drawings=json.loads((ROOT/'references/phmt/drawings/manifest.json').read_text(encoding='utf-8'))
    windows=json.loads((ROOT/'references/phmt/window-change-2025/manifest.json').read_text(encoding='utf-8'))
    for id in ['H01','H02','H03']:
        s=next(x for x in drawings['items'] if x['id']==id)
        sources.append({'id':id,'repo_path':'references/phmt/drawings/'+s['file'],'sha256':s['sha256'],'source_url':s['source_url'],'href':BASE+'phmt-drawings/'+s['file'],'level':s['source_level']})
    for id in ['W01','W06']:
        s=next(x for x in windows['items'] if x['id']==id)
        sources.append({'id':id,'repo_path':'references/phmt/window-change-2025/'+s['files'][0]['file'],'sha256':s['files'][0]['sha256'],'source_url':s['source_url'],'href':BASE+'window-change-2025/'+s['files'][0]['file'],'level':s['source_level']})
    for s in sources: assert sha(ROOT/s['repo_path'])==s['sha256']
    data['sources']=sources
    (LIB/'assets').mkdir(exist_ok=True,parents=True)
    WORK.mkdir(exist_ok=True,parents=True)
    def crop(id,page,rect,name):
        source=next(x for x in sources if x['id']==id)
        prefix=WORK/f'{id}-{page:02}'
        if not prefix.with_suffix('.png').exists():
            subprocess.run(['pdftoppm','-f',str(page),'-l',str(page),'-scale-to','3000','-singlefile','-png',str(ROOT/source['repo_path']),str(prefix)],check=True,capture_output=True)
        with Image.open(prefix.with_suffix('.png')) as im:
            # Rectangles are normalized against the reviewed 1500px previews.
            k=im.width/1500
            im.crop(tuple(round(v*k) for v in rect)).convert('RGB').save(LIB/'assets'/name,'WEBP',quality=94,method=6)
        return 'assets/'+name
    for p in data['plans']:
        for stage in ['original','notice','combined']:
            for mirror in [False,True]:
                name=f'{p["id"]}-{stage}-'+('mirror' if mirror else 'source')
                write(LIB/'assets'/f'{name}.svg',svg_plan(p,stage,mirror))
        p['extracts']={
            'plan':crop('W01',p['notice_page'],p['plan_crop'],f'{p["id"]}-source-plan.webp'),
            'notice':crop('W01',p['notice_page'],[0,0,1500,1125],f'{p["id"]}-2025-notice.webp'),
            'scope':crop('W06',p['scope_page'],[30,105,1470,1050],f'{p["id"]}-2026-scope.webp'),
            'balcony':crop('W06',p['balcony_page'],p['balcony_crop'],f'{p["id"]}-2026-balcony-selected.webp'),
            'both':crop('W06',p['both_page'],[15,510,1400,1010],f'{p["id"]}-2026-both-selected.webp'),
        }
    write(LIB/'manifest.json',json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    source_map={s['id']:s for s in sources}
    def href(id,page=None): return source_map[id]['href']+(f'#page={page}' if page else '')
    cards=[]
    sheets=[]
    for p in data['plans']:
        id=p['id']
        window_note='客厅拆除窗下墙改落地窗；窗顶按立面比例约2200mm，下框齐地。层高固定3000mm为项目模型值，非资料直接标注。' if id=='A' else '原900mm高窗台窗 → 公示落地窗；室内仍有900mm高内衬墙。'
        cards.append(f'''<article class="plan-card" id="{id}"><div class="card-head"><div><span class="kicker">{p['family']}</span><h2>{id} · 约{p['area']}㎡</h2></div><p>{p['program']}</p></div>
<p class="alias">{p['alias']}</p><p>{p['layout_note']}</p>
<div class="diagram-grid"><figure><img class="diagram" src="assets/{id}-combined-source.svg" alt="{id}户型窗改综合标注示意"/><figcaption>W01 图向 · {p['source_orientation']}</figcaption></figure><figure><img class="diagram" src="assets/{id}-combined-mirror.svg" alt="{id}户型左右镜像示意"/><figcaption>左右镜像示意 · 文字保持正读</figcaption></figure></div>
<div class="versions" role="group" aria-label="{id}图纸版本"><button data-stage="original">原窗方案</button><button data-stage="notice">2025外窗公示</button><button data-stage="combined" aria-pressed="true">两轮综合标注</button></div>
<p class="stage-caption" role="status">两轮资料位置叠加，非竣工图；②只封阳台 / ②③一起封两种范围均保留。</p>
<div class="downloads"><a class="svg-download" href="assets/{id}-combined-source.svg" download>图向 SVG</a><a class="png-download" href="assets/{id}-combined-source.png" download>图向 PNG</a><a class="mirror-svg-download" href="assets/{id}-combined-mirror.svg" download>镜像 SVG</a><a class="mirror-png-download" href="assets/{id}-combined-mirror.png" download>镜像 PNG</a><a href="{href('H0'+str(data['plans'].index(p)+1))}" target="_blank" rel="noopener">销售户型原图</a><a href="{href('W01',p['notice_page'])}" target="_blank" rel="noopener">2025原件第{p['notice_page']}页</a><a href="{href('W06',p['scope_page'])}" target="_blank" rel="noopener">2026范围原件第{p['scope_page']}页</a></div>
<div class="changes"><div><b class="orange">① {p['change_room']}外窗</b><p>{window_note}</p></div><div><b class="teal">②③ 南侧封窗</b><p>社区汇总：{p['selected']}。{p['scope_note']}</p></div></div>
<details><summary>查看本户型的原图、封窗样式与尺寸说明</summary><div class="evidence"><figure><img src="{p['extracts']['plan']}" alt="W01第{p['notice_page']}页平面原图局部"/><figcaption>2025平面原图局部，标注及红框原样保留。与重绘示意分开。</figcaption></figure><figure><img src="{p['extracts']['scope']}" alt="W06第{p['scope_page']}页两种封窗范围"/><figcaption>W06第{p['scope_page']}页：只封生活阳台 / 生活阳台及设备平台。原件以西向示例，东向需镜像；不能混用原图左右位置。</figcaption></figure><figure><img src="{p['extracts']['balcony']}" alt="{id}只封阳台所选方案"/><figcaption>只封阳台：W06第{p['balcony_page']}页 · {p['selected']}。</figcaption></figure><figure><img src="{p['extracts']['both']}" alt="{id}阳台及设备平台所选方案"/><figcaption>阳台及设备平台：W06第{p['both_page']}页 · {p['selected']}。</figcaption></figure></div><p class="dimension">{p['dimensions']}</p><p class="caution">{p['caution']}</p><a href="{href('W01',p['notice_page'])}">完整2025前后立面对照</a> · <a href="{href('W06',p['both_page'])}">完整2026封窗立面</a></details></article>''')
        sheets.append(f'''<section class="sheet"><div class="sheet-header"><span>PHMT / FLOOR PLANS / 2026.12.01</span><b>{id} · 约{p['area']}㎡ · {p['family']}</b></div><div class="print-diagrams"><img src="assets/{id}-combined-source.svg"/><img src="assets/{id}-combined-mirror.svg"/></div><div class="print-notes"><h3>{p['program']}</h3><p>{p['alias']}</p><p>{p['source_orientation']}；右图为左右镜像示意。</p><p>① {p['change_room']}：{window_note}</p><p>② 生活阳台封窗；③ 南侧设备平台封窗。两种范围均保留，最终范围待确认。</p><p>{p['selected']}为社区汇总所选样式，不代表已审批或竣工。</p><p>{p['layout_note']}</p><p>线位按W01平面整理；W06用于封窗范围。图示不按比例，墙厚、门宽、结构性质未实测。</p></div><footer>资料定位：W01第{p['notice_page']}页；W06第{p['scope_page']}页。图纸版权归原权利人。 / {len(sheets)+2}</footer></section>''')
        sheets.append(f'''<section class="sheet"><div class="sheet-header"><span>PHMT / WINDOW DETAILS</span><b>{id} · 两轮窗改与所选封窗立面</b></div><div class="print-source"><figure><img src="{p['extracts']['notice']}"/><figcaption>W01第{p['notice_page']}页 · 外窗调整前后完整图面</figcaption></figure><div><figure><img src="{p['extracts']['balcony']}"/><figcaption>W06第{p['balcony_page']}页 · 只封阳台 · {p['selected']}</figcaption></figure><figure><img src="{p['extracts']['both']}"/><figcaption>W06第{p['both_page']}页 · 阳台及设备平台 · {p['selected']}</figcaption></figure></div></div><div class="print-bottom"><p>{p['dimensions']}</p><p>{p['caution']}</p><p>{p['scope_note']}</p></div><footer>图面为已归档公开资料的局部摘录；具体尺寸由后续厂家深化。 / {len(sheets)+2}</footer></section>''')
    rows=''.join(f'<tr><td>{p["id"]} · {p["area"]}㎡</td><td>{p["program"]}</td><td>{p["change_room"]} / W01 p{p["notice_page"]}</td><td>{p["selected"]} / W06 p{p["both_page"]}</td></tr>' for p in data['plans'])
    intro=f'''<section class="sheet intro"><div class="sheet-header"><span>PHMT / PLAN ATLAS / 2026.12.01</span><b>璞荟铭庭 · 全户型与窗改整理</b></div><h1>三类户型，分清两轮窗改</h1><p class="lead">A 89㎡边套 / B 89㎡中间套 / C 65㎡中间套</p><table><thead><tr><th>户型</th><th>销售图标注</th><th>2025外窗优化</th><th>2026封窗汇总</th></tr></thead><tbody>{rows}</tbody></table><div class="intro-cols"><div><h2>2025：外窗向下扩展</h2><p>A改东西向客厅侧窗；B、C改南向卧室窗。A客厅按最新用户修订拆除窗下墙，改完整落地窗；B/C保留原资料内衬墙表达。</p><h2>2026：增加南侧封窗</h2><p>生活阳台与设备平台另行讨论。A选方案4，B/C选方案2，来自社区投票汇总。只封阳台、连设备平台一起封的范围不能仅凭方案号确定。</p></div><div><h2>读图顺序</h2><p>第2/4/6页：各户型图向及镜像综合标注。<br/>第3/5/7页：2025完整对照与2026所选立面。<br/>第8页：命名、尺寸差异、来源与建模待办。</p><h2>资料边界</h2><p>公示、销售图与社区方案分别保留。未取得正式变更批准图、外窗竣工节点及现场尺寸；重绘示意不是施工图或现状验收图。</p><p>仅整理公开资料及派生图；未读取私人合同照片。</p></div></div><footer>资料重绘 / 8页 / 公开资料归档核对：2026-12-01 / 1</footer></section>'''
    last='''<section class="sheet intro"><div class="sheet-header"><span>PHMT / PROVENANCE & OPEN ITEMS</span><b>名称、图向、尺寸与使用范围</b></div><div class="intro-cols"><div><h2>名称与镜像</h2><p>A = 89-A / 89㎡边套；B = 89-B / 89㎡中间套；C = 2025文件的65-A = 2026的65-C / 65㎡中间套。65-A不是89-A的小面积版本。</p><p>W06第2/6/10页以西向位置为例，并注明东向需对称。重绘左图保持W01图向，右图仅对几何左右镜像，文字保持正读。镜像图不是新增测绘原件，不能据此确定楼号、门牌或所有楼层变体。</p><h2>尺寸冲突保留</h2><p>A方案4的W06第5页：总高2300mm，上段1350mm、下段1000mm，两段和2350mm与总高不符。第3页只封阳台标为1300+1000=2300。未擅自修正原件。</p><p>W01平面开间与W06封窗净宽属于不同资料口径，不能直接拿6200mm总开间减窗宽推墙厚。未标窗高、内衬墙厚、安装节点、承重性质仍待确认。</p><h2>现有3D的使用边界</h2><p>现有89-A模型来自独立布局数据及用户确认的门型、装修；与W06西向示例的同向关系见镜像图。A客厅当前拆墙落地窗已同步三维与烘焙；其余门窗墙线和10°朝向保持，阳台与设备平台未封窗。</p><p>后续多户型建模优先B（89㎡中间套），先核对尺寸、门窗/设备平台和门型，再进入几何与烘焙。当前网页仍只提供89-A三维浏览。</p></div><div><h2>主要依据</h2><p>H01/H02/H03：平台转载销售户型，分别标注三室两厅一卫、三室两厅一卫、两室两厅一卫。不是开发商施工图。</p><p>W01：开发商署名外立面优化方案的社区转载，第8/9/10页为三个户型及外窗前后立面，第1页说明最终以规划批复意见为准。</p><p>W06：社区公开13页封窗方案，第2/6/10页为范围；第3/5、7/8、11/12页包含所选方案。2026-08-29社区投票汇总：89A方案4、89B/65C方案2。</p><p>完整来源、归档相对路径、原件SHA256与裁图定位见manifest.json；重绘几何及解释见plans.json。仅引用已脱敏公共资料。</p><h2>待补</h2><p>正式规划变更批准文件与对应图；最终选定封窗范围和厂家深化；外窗竣工节点/实测；各楼层及门牌对应；A立面高度冲突答复。</p><p>批准和竣工状态未明确前，2025公示、2026社区表决不能合成为“最终竣工版”。</p><h2>在线资料</h2><p>aimspike.github.io/HangZhouPHMT/<br/>preview/main/library/floor-plans/</p><p>原件入口在图文目录中逐页定位。版权归原权利人；整理图用于浏览与方案讨论。</p></div></div><footer>编制日期2026-12-01 / 派生示意与原件分开保存 / 8</footer></section>'''
    template=(ROOT/'scripts/floor_plan_catalog.template.html').read_text(encoding='utf-8')
    write(LIB/'index.html',template.replace('@@CARDS@@',''.join(cards)).replace('@@ROWS@@',rows))
    css=template.split('<style>')[1].split('</style>')[0]
    write(LIB/'booklet.html','<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>璞荟铭庭全户型与窗改整理图册</title><style>'+css+'</style></head><body class="booklet">'+intro+''.join(sheets)+last+'</body></html>')
    lines=['# 璞荟铭庭全户型与窗改整理','', '[图文目录](index.html) · [8页整理图册](floor-plans.pdf) · [图纸与来源包](floor-plans-reviewed.zip) · [来源与裁图定位](manifest.json) · [重绘数据](plans.json)','', '整理日期：2026-12-01。三类户型、六种图向示意、三种资料状态；18张SVG与18张PNG。原窗、2025公示、两轮综合标注分开，综合标注不代表竣工状态。','', '| 户型 | 空间 | 2025外窗 | 2026封窗汇总 |','| --- | --- | --- | --- |']
    lines += [f'| {p["id"]} / {p["area"]}㎡ | {p["program"]} | {p["change_room"]}；{'拆除窗下墙改落地窗' if p['id']=='A' else '内侧仍设900mm内衬墙'} | {p["selected"]}；范围待确认 |' for p in data['plans']]
    for p in data['plans']:
        lines += ['',f'## {p["id"]} · {p["family"]}','',p['alias'],p['layout_note'],p['source_orientation'],p['dimensions'],p['caution'],'',f'图面定位：W01第{p["notice_page"]}页；W06第{p["scope_page"]}页范围、第{p["balcony_page"]}/{p["both_page"]}页所选方案。']
    lines += ['', '## 证据与使用边界','','65-A（2025）与65-C/C（2026）为同一65㎡户型族名称对照；镜像示意不是另一份实测。A外窗在东西向客厅，B/C在南向卧室；A客厅当前按用户修订拆除窗下墙；B/C按原资料保留900mm内衬墙。2026新增南侧生活阳台及设备平台封窗，与2025事项分开。社区汇总选择样式，不足以确定最终封闭范围、审批或竣工状态。','','各图按W01线位作正交示意重绘，不按比例，墙厚、门窗净宽和未标尺寸未实测，不从墙厚推定承重性质。W06图向与W01/H销售图不统一，左右按镜像核对。图册中原图局部另列，原红框与尺寸不改。','','A客厅拆墙落地窗已同步3D与照明/AO/反射；其余门型和朝向保持。优先新增B户型的建议仅为资料层面的后续顺序，多户型3D切换仍待实现。','','## 来源','']
    lines += [f'- {s["id"]}：[{s["level"]}]({s["source_url"]})；[公开原件]({s["href"]})；SHA256 `{s["sha256"]}`。' for s in sources]
    lines += ['', '## 重建','','1. `python scripts/build_floor_plan_catalog.py` 校验归档原件并生成示意、裁图、目录与打印页。','2. `node scripts/export-floor-plans.cjs` 从浏览器输出PDF、18张PNG。','3. `python scripts/build_floor_plan_catalog.py --finalize` 建立哈希、ZIP、公开副本。','4. `node validation/verify-floor-plans.cjs` 检查桌面/移动版切换、下载资源、来源页定位及无外部请求。','','待补正式变更批准图、竣工节点/实测尺寸、封窗最终范围及深化图、楼层/门牌对应、A方案4高度冲突。版权归原权利人。']
    lines[2:2] = ['**当前重绘：[2025落地窗全房间图册](../room-plans-2025/README.md)**：仅2025外窗方案，A/B/C全套及31个房间图；生活阳台、设备平台暂不封窗。', '']
    write(LIB/'README.md',current_atlas_readme(audit_readme('\n'.join(lines)+'\n')))


def finalize():
    assert (LIB/'floor-plans.pdf').is_file()
    assert len(list((LIB/'assets').glob('*.png')))==18
    files=sorted([p for p in LIB.rglob('*') if p.is_file() and p.name not in ['assets.sha256.json','floor-plans-reviewed.zip']])
    hashes={p.relative_to(LIB).as_posix():sha(p) for p in files}
    write(LIB/'assets.sha256.json',json.dumps(hashes,ensure_ascii=False,indent=2)+'\n')
    with zipfile.ZipFile(LIB/'floor-plans-reviewed.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in files+[LIB/'assets.sha256.json']:
            info=zipfile.ZipInfo('floor-plans/'+p.relative_to(LIB).as_posix(),(2026,12,1,0,0,0))
            z.writestr(info,p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
    shutil.copytree(LIB,PUBLIC,dirs_exist_ok=True)
    print(json.dumps({'files':len(files)+2,'svg':18,'png':18,'pdf_bytes':(LIB/'floor-plans.pdf').stat().st_size,'zip_bytes':(LIB/'floor-plans-reviewed.zip').stat().st_size}))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--finalize',action='store_true')
    if parser.parse_args().finalize: finalize()
    else: build()

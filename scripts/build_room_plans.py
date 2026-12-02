"""Draw all PHMT rooms using the 2025 window proposal, without balcony enclosures.

layout.json records transcribed dimension chains separately from approximate
internal tracing. It is independent of the live viewer's plan-layout.json.
Run this, export-room-plans.cjs, then this with --finalize.
"""
import argparse
import hashlib
from html import escape
import json
import math
from pathlib import Path
import shutil
import zipfile
from link_current_atlas import md as current_atlas_readme
from refresh_plan_review_navigation import audit_readme

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / 'references/phmt/room-plans-2025'
PUBLIC = ROOT / 'docs/library/room-plans-2025'
BASE = '../window-change-2025/files/W01-facade-window-optimization-20250825.pdf'
COLORS = {'wall': '#334b56', 'window': '#3e8a9d', 'change': '#c97827',
          'guard': '#8a989f', 'ink': '#223d4a', 'muted': '#617c85'}


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(value, encoding='utf-8', newline='\n')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Drawing:
    def __init__(self):
        self.parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="840" viewBox="0 0 1120 840" role="img">',
                      '<style>text{font-family:"Microsoft YaHei","PingFang SC",sans-serif;fill:#223d4a}.muted{fill:#617c85}</style>',
                      '<rect width="1120" height="840" fill="white"/>']

    def line(self, a, b, color, width=1, dash=None, extra=''):
        self.parts.append(f'<path d="M{a[0]:.2f},{a[1]:.2f} L{b[0]:.2f},{b[1]:.2f}" fill="none" stroke="{color}" stroke-width="{width}"'+(f' stroke-dasharray="{dash}"' if dash else '')+extra+'/>')

    def text(self, x, y, value, size=14, color=None, anchor='start', weight=400):
        lines = value.split('\n')
        for i, line in enumerate(lines):
            self.parts.append(f'<text x="{x:.2f}" y="{y+i*size*1.5:.2f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}"'+(f' style="fill:{color}"' if color else '')+f'>{escape(line)}</text>')

    def wrap(self, x, y, value, width=260, size=14, color=None):
        line = ''
        used = 0
        for char in value:
            w = size * (0.56 if ord(char) < 128 else 1)
            if char == '\n' or used+w > width:
                self.text(x, y, line, size, color)
                y += size*1.6
                line = ''
                used = 0
                if char == '\n':
                    continue
            line += char
            used += w
        if line:
            self.text(x, y, line, size, color)
            y += size*1.6
        return y

    def rect(self, x, y, w, h, fill, stroke='none', width=1, extra=''):
        self.parts.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" {extra}/>')

    def end(self):
        return ''.join(self.parts)+'</svg>'


def transform(p, box, mirror=False, focus=None, margin=0):
    x, y, w, h = box
    bounds = focus or [0, 0, p['width_mm'], p['depth_mm']]
    a, b, c, d = bounds
    scale = min((w-margin*2)/(c-a), (h-margin*2)/(d-b))
    left = x+(w-(c-a)*scale)/2
    top = y+(h-(d-b)*scale)/2

    def point(u, v):
        if mirror:
            u = a+c-u
        return left+(u-a)*scale, top+(v-b)*scale
    return point, scale


def floor(d, p, box, mirror=False, selected=None, focus=None, labels=True, mini=False):
    point, scale = transform(p, box, mirror, focus)
    # Room rectangles are highlight regions only, not additional partitions.
    # Their bounds are never used to compute or publish a room's net area.
    d.parts.append(f'<g data-plan="{p["id"]}" data-role="plan-lines" data-mirror="{str(mirror).lower()}">')
    for i, room in enumerate(p['rooms']):
        x0, y0, x1, y1 = room['bounds']
        a, b = point(x0, y0), point(x1, y1)
        fill = '#fbefe0' if room['changed'] else '#edf3ef' if room['openExterior'] else '#f1f6f6'
        if selected and room['id'] != selected['id']:
            fill = '#fafbfa'
        elif selected:
            fill = '#f8e8ce' if room['changed'] else '#dbeee8'
        d.rect(min(a[0], b[0]), a[1], abs(b[0]-a[0]), b[1]-a[1], fill,
               extra=f'data-room="{room["id"]}"')
    wall = 2.3 if mini else 5.5
    for a, b in p['walls']:
        d.line(point(*a), point(*b), COLORS['wall'], wall, extra=' data-wall="true"')
    for a, b in p['guards']:
        d.line(point(*a), point(*b), 'white', wall+1.5)
        d.line(point(*a), point(*b), COLORS['guard'], 1.1 if mini else 2.4, '6 4', extra=' data-guard="open"')
    for op in p['openings']:
        d.line(point(*op['a']), point(*op['b']), 'white', wall+3)
        if not mini:
            d.line(point(*op['a']), point(*op['b']), '#adb9bd', .75, '3 4')
    for a, b in p['leaves']:
        d.line(point(*a), point(*b), '#7e949b', .8 if mini else 1.3)
    for window in p['windows']:
        a, b = point(*window['a']), point(*window['b'])
        dx, dy = b[0]-a[0], b[1]-a[1]
        length = math.hypot(dx, dy)
        nx, ny = -dy/length, dx/length
        color = COLORS['change'] if window['changed'] else COLORS['window']
        d.line(a, b, 'white', wall+3)
        for offset in [-2.1, 0, 2.1] if not mini else [0]:
            d.line((a[0]+nx*offset, a[1]+ny*offset), (b[0]+nx*offset, b[1]+ny*offset), color, 1 if not mini else 2.5,
                   extra=f' data-window="{window["id"]}" data-changed="{str(window["changed"]).lower()}"')
        if not mini:
            for u in [a, b]:
                d.line((u[0]-nx*3.8, u[1]-ny*3.8), (u[0]+nx*3.8, u[1]+ny*3.8), color, 1)
        if window['changed'] and not mini and not window.get('lining_removed'):
            # A lining band drawn in plan is symbolic, never a measured thickness.
            if p['id'] == 'A':
                inset = (-9 if not mirror else 9, 0)
            else:
                inset = (0, -9)
            d.line((a[0]+inset[0], a[1]+inset[1]), (b[0]+inset[0], b[1]+inset[1]), COLORS['change'], 3, '7 3', extra=' data-lining-height-mm="900"')
    if labels:
        for i, room in enumerate(p['rooms']):
            if selected and room['id'] != selected['id']:
                continue
            x0, y0, x1, y1 = room['bounds']
            x, y = point((x0+x1)/2, (y0+y1)/2)
            size = 12 if room['openExterior'] else 15
            name = room['name'].replace('（', '\n（')
            if room['openExterior']:
                name = {'north-platform':'北平台','south-platform':'南平台','balcony':'生活阳台'}[room['key']]
            d.text(x, y-4, name, size, anchor='middle', weight=500)
            if not room['openExterior'] and (y1-y0)*scale > 48:
                d.text(x, y-25, f'{p["id"]}{i+1:02}', 10, COLORS['muted'], anchor='middle')
    if selected and not mini:
        a, b = point(*selected['bounds'][:2]), point(*selected['bounds'][2:])
        d.rect(min(a[0],b[0])-4, a[1]-4, abs(b[0]-a[0])+8, b[1]-a[1]+8, 'none', '#4e988b', 1, 'stroke-dasharray="5 5" data-highlight="approximate-zone"')
    d.parts.append('</g>')
    return point, scale


def dimensions(d, p, point, mirror=False):
    w, h = p['width_mm'], p['depth_mm']
    # Read strings in normal orientation even when geometry is mirrored.
    for side, chain in p['dimensions'].items():
        if not chain:
            continue
        horizontal = side in ['north', 'south']
        pos = 0
        for value in chain:
            if horizontal:
                a, b = point(pos, 0 if side=='north' else h), point(pos+value, 0 if side=='north' else h)
                offset = -31 if side=='north' else 31
                aa, bb = (a[0], a[1]+offset), (b[0], b[1]+offset)
                d.text((aa[0]+bb[0])/2, aa[1]-7, str(value), 11.5, anchor='middle')
            else:
                a, b = point(0 if side=='west' else w, pos), point(0 if side=='west' else w, pos+value)
                direction = (-1 if side=='west' else 1)*(-1 if mirror else 1)
                offset = direction*34
                aa, bb = (a[0]+offset, a[1]), (b[0]+offset, b[1])
                d.text(aa[0]+direction*5, (aa[1]+bb[1])/2+4, str(value), 11.5, anchor='end' if direction<0 else 'start')
            d.line(aa, bb, '#849aa3', .8)
            for u, v in [(a, aa), (b, bb)]:
                d.line(u, v, '#bac8ca', .65)
                d.line((v[0]-3,v[1]-3), (v[0]+3,v[1]+3), '#849aa3', .8)
            pos += value


def header(d, title, subtitle, code):
    d.rect(0, 0, 1120, 98, '#edf3f3')
    d.text(28, 27, 'PHMT / ROOM PLANS / 2025 WINDOW PROPOSAL', 11, COLORS['muted'])
    d.text(28, 60, title, 25, weight=700)
    d.text(28, 85, subtitle, 12)
    d.text(1090, 31, code, 14, anchor='end', weight=700)
    d.line((28, 785), (1092,785), '#cad9db')
    d.text(28, 810, '2026-12-01重绘 · 外侧标注mm，内部线位近似 · 2025公示方案，非竣工或施工图', 11, COLORS['muted'])
    d.text(28, 829, '阳台与设备平台保持开放；未新增封窗。黑色墙线不表示承重判断。', 11, COLORS['muted'])


def whole_plan(p, mirror=False):
    d = Drawing()
    header(d, f'{p["id"]} · {p["area"]}㎡ · 全房间户型图', '2025落地窗方案 / '+('左右镜像示意' if mirror else 'W01原图方向')+' / 原图上方按北向示意', f'{p["id"]}-00'+('M' if mirror else ''))
    d.parts.append(f'<title>{p["id"]}户型全房间重绘，仅2025落地窗</title>')
    point, _ = floor(d, p, [105, 150, 560, 535], mirror)
    dimensions(d, p, point, mirror)
    d.text(764, 142, '房间与空间索引', 19, weight=700)
    for i, room in enumerate(p['rooms']):
        y = 174+i*27
        d.text(765,y,f'{p["id"]}{i+1:02}',12,COLORS['muted'])
        d.text(813,y,room['name'],14, COLORS['change'] if room['changed'] else None)
        if room['changed']:
            d.text(1075,y,'扩窗',11,COLORS['change'],anchor='end')
    y = max(495, 188+len(p['rooms'])*27)
    d.text(764,y,'读图说明',16,weight=700)
    y = d.wrap(764,y+27,('客厅落地窗顶约2200mm，下框齐地；层高固定3000mm、净高2800mm均为模型值。' if p['id']=='A' else '橙色三线：公示落地窗；内侧橙色虚线：900mm高内衬墙的符号，厚度不按比例。'),size=13)
    y = d.wrap(764,y+8,'蓝色三线：原图既有窗。灰色虚线：开放阳台/设备平台围护。',size=13)
    d.wrap(764,y+8,'原图尺寸链为外侧分段标注，不能当作各房间净尺寸。门洞位置沿图示，不承诺门型或净宽。',size=13)
    d.text(100, 757, f'依据：W01第{p["source_page"]}页；变更范围：{p["change_room"]}。镜像不代表楼号或门牌已确认。',12)
    return d.end()


def room_plan(p, room, mirror=False):
    d = Drawing()
    index = p['rooms'].index(room)+1
    code = f'{p["id"]}{index:02}'
    header(d,f'{p["id"]} · {room["name"]} · 分房间图', f'{p["family"]} / '+('左右镜像示意' if mirror else 'W01原图方向')+' / 观察区边界为近似定位',code+('M' if mirror else ''))
    d.parts.append(f'<title>{code} {room["name"]}分房间图，2025落地窗方案</title>')
    x0,y0,x1,y1=room['bounds']
    fx0,fx1=max(-150,x0-700),min(p['width_mm']+150,x1+700)
    fy0,fy1=max(-150,y0-700),min(p['depth_mm']+150,y1+700)
    # A wider crop keeps wall returns, adjoining doorway and exterior context.
    clip='room-clip'
    d.parts.append(f'<defs><clipPath id="{clip}"><rect x="37" y="130" width="695" height="575"/></clipPath></defs><g clip-path="url(#{clip})">')
    floor(d,p,[70,156,625,515],mirror,room,[fx0,fy0,fx1,fy1])
    d.parts.append('</g>')
    d.text(765,137,'在整套户型中的位置',16,weight=700)
    floor(d,p,[798,157,225,230],mirror,room,mini=True,labels=False)
    d.text(764,425,room['name'],19,weight=700)
    y=d.wrap(764,454,room['note'],size=14)
    y=d.wrap(764,y+16,'绿色虚框仅表示本房间观察区；相邻墙、窗、门洞保留在局部图中，不据色块推算净面积。',size=13)
    y=d.wrap(764,y+12,'原图未标室内净尺寸、窗洞净宽和墙厚，分房间图不新增尺寸数字。',size=13)
    if room['changed']:
        d.wrap(764,y+12,('窗顶按立面比例约2200mm，下框与地板齐平；层高固定3000mm、净高2800mm为项目模型值，非图纸直接标注。' if p['id']=='A' else '该窗在立面向下扩展，平面洞口位置不凭空拓宽；内衬墙高900mm，完整窗高与分格待节点图。'),size=13,color=COLORS['change'])
    d.text(45,745,f'来源定位：W01第{p["source_page"]}页 · {code}。虚线开放围护不代表封窗。',12)
    return d.end()


def build():
    data=json.loads((LIB/'layout.json').read_text(encoding='utf-8'))
    window=json.loads((ROOT/'references/phmt/window-change-2025/manifest.json').read_text(encoding='utf-8'))
    source=next(x for x in window['items'] if x['id']=='W01')
    file=source['files'][0]
    repo='references/phmt/window-change-2025/'+file['file']
    assert digest(ROOT/repo)==file['sha256']
    data['sources']=[{'id':'W01','repo_path':repo,'sha256':file['sha256'],'source_url':source['source_url'],'pages':[1,8,9,10]}]
    (LIB/'assets').mkdir(exist_ok=True)
    exports=[]
    cards=[]
    sheets=[]
    family_rows=[]
    for p in data['plans']:
        p['exports']=[]
        for mirror in [False,True]:
            name=p['id']+'-whole-'+('mirror' if mirror else 'source')
            write(LIB/'assets'/(name+'.svg'),whole_plan(p,mirror))
            p['exports'].append(name)
            exports.append({'id':name,'plan':p['id'],'room':None,'mirror':mirror,'svg':'assets/'+name+'.svg','png':'assets/'+name+'.png'})
        roomcards=[]
        for i,room in enumerate(p['rooms']):
            room['number']=f'{p["id"]}{i+1:02}'
            for mirror in [False,True]:
                name=room['id']+'-'+('mirror' if mirror else 'source')
                write(LIB/'assets'/(name+'.svg'),room_plan(p,room,mirror))
                exports.append({'id':name,'plan':p['id'],'room':room['id'],'mirror':mirror,'svg':'assets/'+name+'.svg','png':'assets/'+name+'.png'})
            note=escape(room['note'])
            roomcards.append(f'<article class="room-card" id="{room["id"]}" data-room="{room["id"]}" data-plan="{p["id"]}"><span class="number">{room["number"]}</span><h3>{escape(room["name"])}</h3><a class="image-link" href="assets/{room["id"]}-source.svg" target="_blank" rel="noopener"><img data-source="{room["id"]}" src="assets/{room["id"]}-source.svg" alt="{escape(room["name"])}独立重绘" loading="lazy"></a><p>{note}</p><div class="downloads"><a data-download="svg" data-name="{room["id"]}" href="assets/{room["id"]}-source.svg" download>SVG</a><a data-download="png" data-name="{room["id"]}" href="assets/{room["id"]}-source.png" download>PNG</a></div></article>')
            sheets.append(f'<section class="sheet room-sheet" data-room="{room["id"]}"><img src="assets/{room["id"]}-source.svg" alt="{escape(room["name"])}"/><footer>{room["number"]} / 独立房间图 / W01第{p["source_page"]}页</footer></section>')
        full=f'<section class="sheet whole-sheet"><img src="assets/{p["id"]}-whole-source.svg" alt="{p["id"]}完整户型"/><footer>{p["id"]} / 全房间户型 / W01第{p["source_page"]}页</footer></section>'
        # Place each family overview before its room pages.
        sheets.insert(len(sheets)-len(p['rooms']),full)
        family_rows.append(f'<tr><td><a href="#{p["id"]}">{p["id"]} · {p["family"]}</a></td><td>{p["program"]}</td><td>{p["change_room"]}</td><td>{len(p["rooms"])}个</td><td>W01第{p["source_page"]}页</td></tr>')
        cards.append(f'<section class="family" id="{p["id"]}" data-family="{p["id"]}"><div class="family-heading"><div><span class="eyebrow">{p["program"]}</span><h2>{p["id"]} · {p["area"]}㎡ · {p["family"]}</h2></div><p>{len(p["rooms"])}个房间/开放空间</p></div><div class="whole"><a class="image-link" href="assets/{p["id"]}-whole-source.svg" target="_blank" rel="noopener"><img data-source="{p["id"]}-whole" src="assets/{p["id"]}-whole-source.svg" alt="{p["id"]}全房间户型图"/></a></div><div class="downloads"><a data-download="svg" data-name="{p["id"]}-whole" href="assets/{p["id"]}-whole-source.svg" download>整套SVG</a><a data-download="png" data-name="{p["id"]}-whole" href="assets/{p["id"]}-whole-source.png" download>整套PNG</a><a href="{BASE}#page={p["source_page"]}" target="_blank" rel="noopener">原方案第{p["source_page"]}页 ↗</a></div><h3>全部房间与开放空间</h3><div class="rooms">'+''.join(roomcards)+'</div></section>')
    data['exports']=exports
    data['counts']={'families':3,'wholeOrientations':6,'spaces':sum(len(p['rooms']) for p in data['plans']),'svg':len(exports),'png':len(exports),'pdfPages':1+len(sheets)+3}
    write(LIB/'manifest.json',json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    # Only W01-derived evidence is copied into this delivery; W06 is excluded.
    evidences=[]
    for p in data['plans']:
        source_path=ROOT/f'references/phmt/floor-plans/assets/{p["id"]}-2025-notice.webp'
        target=LIB/'evidence'/f'{p["id"]}-W01-page{p["source_page"]}.webp'
        target.parent.mkdir(exist_ok=True)
        shutil.copyfile(source_path,target)
        evidences.append(f'<section class="sheet evidence-sheet"><div class="print-header"><span>W01第{p["source_page"]}页</span><h2>{p["id"]} · 外窗变更前后原图</h2></div><img src="evidence/{target.name}" alt="W01原件摘录"/><p>原件摘录保持原图标注。A客厅派生图按用户最新修订拆除窗下墙；原文内衬墙说明仍可在此核对。图中2025外窗调整不包含阳台或设备平台封窗。</p></section>')
    template=(ROOT/'scripts/room_plans.template.html').read_text(encoding='utf-8')
    text=template.replace('@@FAMILIES@@',''.join(cards)).replace('@@ROWS@@',''.join(family_rows))
    write(LIB/'index.html',text)
    css=text.split('<style>')[1].split('</style>')[0]
    cover=f'''<section class="sheet cover"><span class="eyebrow">PHMT / 2025 WINDOW PROPOSAL / 2026.12.01</span><h1>全户型与分房间重绘图册</h1><p class="lead">A、B、C三类户型 · 31个房间/开放空间 · 38页</p><table><thead><tr><th>户型</th><th>销售图口径</th><th>本次落地窗位置</th><th>分房间图</th><th>来源</th></tr></thead><tbody>{''.join(family_rows)}</tbody></table><div class="cover-cols"><div><h2>本次采用</h2><p>仅采用2025年外窗公示方案。A调整东西向客厅，B/C调整南向主卧（避难间）。A客厅按用户最新修订拆除窗下墙和内衬墙，改完整落地窗；B/C保留原资料表达。</p><h2>开放空间</h2><p>生活阳台、北/南设备平台按原图围护保持开放。不增加封窗线、不采用封窗样式和尺寸。它们仍有独立空间图，便于核对边界。</p></div><div><h2>尺寸与图向</h2><p>外侧尺寸链按原图转录，单位mm；内部墙线、门洞和未标尺寸为近似描图，不是实测净尺寸。左右镜像SVG/PNG单独提供，文字正读。</p><h2>读图与状态</h2><p>整套图后依次列出所有房间图；末3页为W01第8/9/10页原件摘录。原方案最终以规划批复意见为准，当前不是竣工图或施工图。</p></div></div><footer>来源：开发商署名公示附件的社区转载W01；未取得批准图及最终窗节点。图面版权归原权利人。</footer></section>'''
    write(LIB/'booklet.html','<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><title>璞荟铭庭2025落地窗全房间重绘</title><style>'+css+'</style></head><body class="booklet">'+cover+''.join(sheets)+''.join(evidences)+'</body></html>')
    lines=['# 2025落地窗方案 · 全户型与分房间重绘','', '[图文目录](index.html) · [38页全房间图册](room-plans.pdf) · [SVG/PNG与来源包](room-plans-reviewed.zip) · [重绘数据](layout.json) · [图纸及来源目录](manifest.json)','', '2026-12-01按用户要求重绘。仅采用2025落地窗方案，暂不纳入设备平台或生活阳台封窗。三类户型、31个房间/开放空间、两种左右图向，共68张SVG和68张PNG。','', '| 户型 | 房间/空间数 | 落地窗位置 | 原件定位 |','| --- | --- | --- | --- |']
    for p in data['plans']:
        lines.append(f'| {p["id"]} · {p["family"]} | {len(p["rooms"])} | {p["change_room"]}，{'拆除窗下墙改落地窗' if p['id']=='A' else '内侧900mm内衬墙'} | [W01第{p["source_page"]}页]({BASE}#page={p["source_page"]}) |')
    for p in data['plans']:
        lines+=['',f'## {p["id"]} · {p["family"]}','',f'[整套SVG](assets/{p["id"]}-whole-source.svg) · [整套PNG](assets/{p["id"]}-whole-source.png) · [镜像SVG](assets/{p["id"]}-whole-mirror.svg)','']
        lines += [f'- {room["number"]} [{room["name"]}](assets/{room["id"]}-source.svg)：{room["note"]}' for room in p['rooms']]
    lines+=['','## 绘图规则与修正','']+['- '+x for x in data['review_corrections']]
    lines+=['','外侧尺寸链按W01转录；内部线位按原图近似描图，房间色块和绿色观察区不代表精确面积。橙色三线表示变更外窗；A客厅拆除窗下墙，不绘内衬墙；B/C内侧橙色虚线仍表示原资料900mm内衬墙（厚度不按比例）；蓝色表示既有窗，灰色虚线表示开放围护。未画明确门扇的开口不自行确定门型。','', '## 来源及边界','', f'[W01公示转载页]({source["source_url"]})；公开源文件SHA256 `{file["sha256"]}`。仅使用已复核公开材料，无私人合同或W06封窗几何输入。','']+['- '+x for x in data['limitations']]
    lines+=['','## 重建','', '1. `python scripts/build_room_plans.py`','2. `node scripts/export-room-plans.cjs`','3. `python scripts/build_room_plans.py --finalize`','4. `python validation/verify_room_plans.py` 与 `node validation/verify-room-plans.cjs`','', 'A客厅拆墙落地窗已同步当前三维模型与烘焙，其余房间沿原图。']
    write(LIB/'README.md',current_atlas_readme(audit_readme('\n'.join(lines)+'\n')))
    print(json.dumps(data['counts']))


def finalize():
    data=json.loads((LIB/'manifest.json').read_text(encoding='utf-8'))
    from pypdf import PdfReader, PdfWriter
    reader=PdfReader(LIB/'room-plans.pdf')
    if not reader.outline:
        writer=PdfWriter()
        writer.append(reader,import_outline=False)
        writer.add_outline_item('目录与绘图范围',0)
        page=1
        for p in data['plans']:
            family=writer.add_outline_item(p['id']+' · '+p['family'],page)
            page+=1
            for room in p['rooms']:
                writer.add_outline_item(room['number']+' '+room['name'],page,parent=family)
                page+=1
        for p in data['plans']:
            writer.add_outline_item(p['id']+' · W01第'+str(p['source_page'])+'页原图',page)
            page+=1
        writer.add_metadata({'/Title':'璞荟铭庭2025落地窗方案全房间重绘','/Author':'PHMT Reference Library'})
        buffer=__import__('io').BytesIO()
        writer.write(buffer)
        (LIB/'room-plans.pdf').write_bytes(buffer.getvalue())
    assert len(list((LIB/'assets').glob('*.svg')))==68
    assert len(list((LIB/'assets').glob('*.png')))==68
    files=sorted(p for p in LIB.rglob('*') if p.is_file() and p.name not in ['assets.sha256.json','room-plans-reviewed.zip'])
    hashes={p.relative_to(LIB).as_posix():digest(p) for p in files}
    write(LIB/'assets.sha256.json',json.dumps(hashes,ensure_ascii=False,indent=2)+'\n')
    with zipfile.ZipFile(LIB/'room-plans-reviewed.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in files+[LIB/'assets.sha256.json']:
            info=zipfile.ZipInfo('room-plans-2025/'+p.relative_to(LIB).as_posix(),(2026,12,1,0,0,0))
            z.writestr(info,p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
    shutil.copytree(LIB,PUBLIC,dirs_exist_ok=True)
    print(json.dumps({'files':len(files)+2,'svg':68,'png':68,'pdf_bytes':(LIB/'room-plans.pdf').stat().st_size,'zip_bytes':(LIB/'room-plans-reviewed.zip').stat().st_size}))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--finalize',action='store_true')
    if parser.parse_args().finalize:
        finalize()
    else:
        build()

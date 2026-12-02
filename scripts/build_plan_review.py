"""Evidence-led audit report for all three PHMT plan families.

The data records manual source-image tracing and black-region transcription.
It never derives bearing capacity or contractual delivery obligations from pixels.
"""
from pathlib import Path
import argparse
import base64
import csv
from html import escape
import hashlib
import io
import json
import math
import shutil
import sys
import zipfile
from link_current_atlas import md as current_atlas_readme

from PIL import Image
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader

from build_room_plans import Drawing

ROOT=Path(__file__).resolve().parents[1]
LIB=ROOT/'references/phmt/plan-review-20261201'
PUBLIC=ROOT/'docs/library/plan-review-20261201'
INK='#243e4a'
BLUE='#177f9b'
RED='#b34548'
ORANGE='#ba741d'
GRAY='#879ba2'


def write(p,s):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(s,encoding='utf-8',newline='\n')


def image_uri(path):
    # A drawing must also render its originals when embedded as an HTML img.
    # Browsers suppress external subresources of SVG images in that context.
    mime='image/png' if path.suffix.lower()=='.png' else 'image/jpeg'
    return 'data:'+mime+';base64,'+base64.b64encode(path.read_bytes()).decode('ascii')


class Page(Drawing):
    def __init__(self,title,subtitle,code):
        self.parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1100" viewBox="0 0 1600 1100" role="img">',
                    f'<title>{escape(title)}</title>',
                    '<style>text{font-family:"Microsoft YaHei","PingFang SC",sans-serif;fill:#243e4a}</style>',
                    '<rect width="1600" height="1100" fill="white"/>']
        self.rect(0,0,1600,110,'#edf3f4')
        self.text(32,29,'PHMT / DRAWING REVIEW / 2026.12.01',15,GRAY)
        self.text(32,66,title,32,weight=700)
        self.text(32,95,subtitle,16)
        self.text(1565,31,code,18,anchor='end',weight=700)
        self.line((32,1024),(1568,1024),'#c9d8db')
        self.text(32,1054,'资料复审示意 · 原图外侧分段标注mm，内部线位近似；非结构鉴定、施工图或交付合同。',16,GRAY)
        self.text(32,1081,'实黑标记仅转录源图，不自动等同承重墙；门窗是否交付及规格须与开发商图纸/合同核对。',16,GRAY)


def trans(p,box,mirror=False):
    x,y,w,h=box;a,b,c,d=p['bounds'];s=min(w/(c-a),h/(d-b));left=x+(w-(c-a)*s)/2;top=y+(h-(d-b)*s)/2
    def point(u,v):return left+((a+c-u if mirror else u)-a)*s,top+(v-b)*s
    return point,s


def plan(d,p,box,mirror=False,structural=False):
    point,s=trans(p,box,mirror)
    d.parts.append(f'<g data-family="{p["id"]}" data-geometry="reviewed-source-trace" data-mirror="{str(mirror).lower()}">')
    for chain in p['walls']:
        for a,b in zip(chain,chain[1:]):
            d.line(point(*a),point(*b),INK,5,extra=' data-wall="true"')
    for a,b in p['guards']:
        d.line(point(*a),point(*b),'white',8)
        d.line(point(*a),point(*b),GRAY,2.1,'8 5',extra=' data-guard="open"')
    # Draw clear openings first; the schedule keeps a door aperture distinct
    # from proof that a leaf is supplied and installed by the developer.
    for door in p['doors']:
        a,b=point(*door['a']),point(*door['b'])
        d.line(a,b,'white',9)
        color=BLUE if door['kind']=='entry' else ORANGE
        d.line(a,b,color,1.4,'7 4',extra=f' data-opening="{door["id"]}" data-installed-leaf-confirmed="false"')
    # Actual black source regions are drawn before windows to avoid painting
    # a glazing opening as a continuous structural strip.
    for group in p['black_groups']:
        for x0,y0,x1,y1 in group['rects']:
            a,b=point(x0,y0),point(x1,y1)
            d.rect(min(a[0],b[0]),a[1],abs(b[0]-a[0]),b[1]-a[1],RED if structural else '#61434b',extra=f'data-black-source="{group["id"]}" data-confirmed-bearing="false"')
    for window in p['windows']:
        a,b=point(*window['a']),point(*window['b']);dx,dy=b[0]-a[0],b[1]-a[1];length=math.hypot(dx,dy);nx,ny=-dy/length,dx/length
        d.line(a,b,'white',9)
        for k in [-3,0,3]:
            d.line((a[0]+nx*k,a[1]+ny*k),(b[0]+nx*k,b[1]+ny*k),BLUE,1.25,extra=f' data-window="{window["id"]}" data-changed="{str(window["changed"]).lower()}"')
        if window['changed']:
            inset=1 if p['id']=='A' and not mirror else -1
            d.line((a[0]+nx*9*inset,a[1]+ny*9*inset),(b[0]+nx*9*inset,b[1]+ny*9*inset),ORANGE,3,'8 5',extra=' data-source-lining-height-mm="900"')
    for x,y,label in p['labels']:
        u,v=point(x,y)
        if '平台' in label:
            v+=-8 if '北' in label else 15
        d.text(u,v,label.replace('/','\n'),17 if '平台' not in label else 14,anchor='middle')
    if not structural:
        for op in p['windows']+p['doors']:
            a,b=point(*op['a']),point(*op['b']);x=(a[0]+b[0])/2;y=(a[1]+b[1])/2
            vert=op['a'][0]==op['b'][0]
            if vert:
                x+=-30 if op.get('side')=='west' else 28
            else:y+=-15 if op.get('side')=='north' else 21
            d.text(x,y,op['id'].split('-')[1],13,BLUE if op.get('changed') is not None or op.get('kind')=='entry' else ORANGE,anchor='middle',weight=700)
    d.parts.append('</g>')
    return point,s


def dims(d,p,point,mirror=False):
    x0,y0,x1,y1=p['bounds'];w,h=p['size']
    for side,chain in p['dims'].items():
        pos=0;horizontal=side in ['north','south']
        for value in chain:
            if horizontal:
                aa=point(x0+(x1-x0)*pos/w,y0 if side=='north' else y1);bb=point(x0+(x1-x0)*(pos+value)/w,y0 if side=='north' else y1)
                off=-42 if side=='north' else 42;a,b=(aa[0],aa[1]+off),(bb[0],bb[1]+off)
                d.text((a[0]+b[0])/2,a[1]-9,str(value),15,anchor='middle')
            else:
                aa=point(x0 if side=='west' else x1,y0+(y1-y0)*pos/h);bb=point(x0 if side=='west' else x1,y0+(y1-y0)*(pos+value)/h)
                sign=(-1 if side=='west' else 1)*(-1 if mirror else 1);off=sign*48;a,b=(aa[0]+off,aa[1]),(bb[0]+off,bb[1]);d.text(a[0]+sign*7,(a[1]+b[1])/2+5,str(value),15,anchor='end' if sign<0 else 'start')
            d.line(a,b,'#8298a2',1)
            for u,v in [(aa,a),(bb,b)]:d.line(u,v,'#b4c6cb',.8);d.line((v[0]-4,v[1]-4),(v[0]+4,v[1]+4),'#8298a2',1)
            pos+=value


def reviewed_plan(p,mirror=False):
    d=Page(f'{p["id"]} · {p["family"]} · 审核后平面与门窗定位','原公示方案基准 / '+('左右镜像；文字正读' if mirror else 'W01图向；图上方按北向示意')+' / 外窗W、门洞D、实黑区域S分别编号',p['id']+'-P'+('M' if mirror else ''))
    point,s=plan(d,p,[125,187,800,690],mirror)
    dims(d,p,point,mirror)
    d.text(1050,155,'建筑门窗核对索引',23,weight=700)
    y=194
    for window in p['windows']:
        d.text(1050,y,window['id'],16,BLUE,weight=700);y=d.wrap(1142,y,window['name'],width=380,size=16)+12
    d.text(1050,y+10,'门洞分类',21,weight=700);y+=48
    for door in p['doors']:
        d.text(1050,y,door['id'],15,BLUE if door['kind']=='entry' else ORANGE)
        y=d.wrap(1142,y,door['name'],width=380,size=15)+5
    d.text(70,945,'图例：深红实黑=原图结构待核部位；蓝色=建筑外窗/入户门核对项；赭色=套内/阳台洞口待确认。',16)
    d.text(70,977,'平面按原图重新描核，未采用未来封窗。A原公示内衬墙与当前用户修订的差异见专项立面页。',16)
    return d.end()


def black_overlay(p):
    d=Page(f'{p["id"]} · 承重/结构部位待核图','原始平面图实黑区域逐组转录；无结构施工图，不能认定全部标色区域已确认承重',p['id']+'-S')
    src=next((LIB/'images').glob(p['id']+'-source-plan.*'));im=Image.open(src);iw,ih=im.size
    box=(70,135,850,830);s=min(box[2]/iw,box[3]/ih);ox=box[0]+(box[2]-iw*s)/2;oy=box[1]
    d.parts.append(f'<image href="{image_uri(src)}" x="{ox}" y="{oy}" width="{iw*s}" height="{ih*s}"/>')
    for i,g in enumerate(p['black_groups']):
        centers=[]
        for x0,y0,x1,y1 in g['rects']:
            d.rect(ox+x0*s,oy+y0*s,(x1-x0)*s,(y1-y0)*s,RED,RED,.8,'fill-opacity=".30" data-black-source="'+g['id']+'" data-confirmed-bearing="false"')
            centers.append(((x0+x1)/2,(y0+y1)/2))
        x=sum(a for a,b in centers)/len(centers);y=sum(b for a,b in centers)/len(centers);rowy=185+i*51
        d.line((ox+x*s,oy+y*s),(970,rowy-6),'#c6a3a6',.8)
        d.text(984,rowy,g['id'],16,RED,weight=700)
        d.text(1090,rowy,'实黑转录 / 结构待核',16)
    d.text(970,140,'承重墙标记的审核口径',22,weight=700)
    y=max(815,210+len(p['black_groups'])*51)
    d.wrap(970,y,'本页红色只叠加在原图实黑块上，空心双线墙不自动染色。未取得墙柱表、结构变更或承重鉴定，确认承重数量记为“未能确认”，不等于没有承重墙。',width=560,size=16)
    d.text(70,989,f'来源：W01第{p["page"]}页原始平面嵌图，原图不改；结构待核编号共{len(p["black_groups"])}组。',16)
    return d.end()


def facades(p):
    d=Page(f'{p["id"]} · 四向外立面门窗位置展开','横向位置来自审核平面；竖向、窗高和分格无尺寸资料者为符号占位，不是施工立面',p['id']+'-E')
    names={'north':'北向 / N','south':'南向 / S','east':'东向 / E','west':'西向 / W'}
    x0,y0,x1,y1=p['bounds']
    for i,side in enumerate(['north','south','east','west']):
        bx=45+i%2*790;by=155+i//2*410;bw=720
        d.text(bx,by,names[side],24,weight=700)
        d.rect(bx,by+22,bw,260,'#f6f8f7','#cddcdd')
        d.line((bx+26,by+250),(bx+bw-25,by+250),INK,1.5)
        ops=[o for o in p['windows'] if o['side']==side]+[o for o in p['doors'] if o['side']==side and o['kind']=='entry']
        for j,o in enumerate(ops):
            if side in ['north','south']:
                lo,hi=sorted([o['a'][0],o['b'][0]]);a=(lo-x0)/(x1-x0);b=(hi-x0)/(x1-x0)
                if side=='north':a,b=1-b,1-a
            else:
                lo,hi=sorted([o['a'][1],o['b'][1]]);a=(lo-y0)/(y1-y0);b=(hi-y0)/(y1-y0)
                if side=='east':a,b=1-b,1-a
            xx=bx+26+a*(bw-52);ww=max(22,(b-a)*(bw-52));changed=o.get('changed',False);entry=o.get('kind')=='entry'
            bottom=by+250;top=by+78 if changed or entry else by+105
            d.rect(xx,top,ww,bottom-top if changed or entry else 105,'#e0eff2',BLUE,2,extra='data-elevation-opening="'+o['id']+'"')
            d.text(xx+ww/2,by+51+j%2*19,o['id'],14,BLUE,anchor='middle',weight=700)
            if changed:
                if p['id']=='A':
                    # Native east exterior view: left wide, right narrow.
                    narrow_left=side=='west';split=xx+ww*(1/3 if narrow_left else 2/3)
                    d.line((split,top),(split,bottom),BLUE,2)
                    d.line((xx if narrow_left else split,bottom-65),(split if narrow_left else xx+ww,bottom-65),BLUE,2)
                else:d.text(xx+ww/2,top+55,'分格待深化',12,anchor='middle')
                d.rect(xx,bottom-65,ww,65,'#efd8ba','none',extra='fill-opacity=".55" data-source-lining="900"')
            elif entry:d.line((xx+ww-4,top),(xx+ww-4,bottom),BLUE,1)
            else:
                d.text(xx+ww/2,top+52,'?',18,anchor='middle')
        if side=='south':
            d.text(bx+29,by+278,'生活阳台/设备平台：原开放围护，未画新增封窗。',14,GRAY)
        else:d.text(bx+29,by+278,'普通窗仅定位，符号窗高/窗台不作尺寸依据。',14,GRAY)
        if not ops:d.text(bx+bw/2,by+146,'本图该向未识别独立外窗；不表示整栋同向无窗。',16,GRAY,anchor='middle')
        d.text(bx,by+317,'退台平面的不同墙段按方向展开，非遮挡后的整栋正投影。',14)
        d.text(bx,by+343,'W/D编号与审核平面、交付表一一对应；立面箭头按室外看向墙。',14)
    d.text(45,998,'改窗高度示意保留原文900mm内衬墙；A当前去墙修订另列，2200/3000模型值不用于开发商交付核定。',16)
    return d.end()


def detail(p):
    d=Page(f'{p["id"]} · 改动外窗立面、内侧与节点核对','原始立面图与当前修订严格区分；宽度/窗高/五金节点未取得正式尺寸',p['id']+'-W')
    after=next((LIB/'images').glob(p['id']+'-source-after.*'));before=next((LIB/'images').glob(p['id']+'-source-before.*'))
    d.text(40,151,'原始调整前立面',21,weight=700)
    d.text(800,151,'原始调整后立面',21,weight=700)
    for x,src in [(40,before),(800,after)]:
        im=Image.open(src);iw,ih=im.size;scale=min(710/iw,410/ih)
        d.parts.append(f'<image href="{image_uri(src)}" x="{x+(710-iw*scale)/2}" y="175" width="{iw*scale}" height="{ih*scale}"/>')
    d.text(50,627,'原公示方案：内侧900mm内衬墙',23,ORANGE,weight=700)
    d.rect(95,668,500,210,'#e1eff3',BLUE,3)
    d.rect(95,803,500,75,'#e7d2b7',ORANGE,2,extra='data-original-lining="900"')
    if p['id']=='A':
        d.line((428,668),(428,878),BLUE,3);d.line((428,803),(595,803),BLUE,3)
        d.text(95,921,'外侧宽玻璃＋窄列上下格（图面比例；非尺寸）',17)
    else:d.text(345,758,'实际分格/开启扇待门窗深化',19,anchor='middle')
    d.text(620,842,'900',19,ORANGE)
    if p['id']=='A':
        d.text(830,627,'A当前用户修订（非开发商承诺）',23,RED,weight=700)
        d.rect(850,668,500,210,'#e1eff3',BLUE,3)
        d.line((1183,668),(1183,878),BLUE,3);d.line((1183,803),(1350,803),BLUE,3)
        d.line((850,878),(1350,878),INK,3)
        d.wrap(830,918,'按用户要求移除内衬墙/窗台，框顶约2200mm、层高3000mm为当前模型值。正式交付能否如此实施及安全构造，需开发商变更图和节点。',width=700,size=17)
    else:
        d.text(830,627,'室内剖面核对位置（非施工节点）',23,weight=700)
        d.line((1040,673),(1040,878),BLUE,5);d.rect(1053,803,60,75,'#e7d2b7',ORANGE,2)
        d.line((930,878),(1210,878),INK,3);d.text(1135,842,'900mm',20,ORANGE)
        d.wrap(830,918,'仅确认原文字中的高度要求；墙厚、玻璃构造、窗框锚固、排水与防坠节点未提供。不得从示意厚度反算施工尺寸。',width=700,size=17)
    return d.end()


def typical_doors(p):
    d=Page(f'{p["id"]} · 门窗典型立面与开发商交付核对','图中可识别的建筑部件不等同于已取得交付规格；未知项用问号表示',p['id']+'-D')
    blocks=[('入户门','开发商建筑交付重点核对项','门型、净宽高、防火/防盗等级、五金及门槛待表。','entry'),('普通外窗','开发商建筑交付重点核对项','窗净宽高、型材、玻璃、开启扇、节能及防渗性能待表。','window'),('套内门洞','开口存在，门扇交付未证明','卧室、书房、厨房、卫生间、储藏间是否安装成品门，需交付清单。','internal'),('阳台门/开放平台围护','门系统和围护规格待确认','生活阳台通口未明确门窗系统；平台不按未来封窗方案绘制。','balcony')]
    for i,(title,status,note,kind) in enumerate(blocks):
        x=55+i%2*790;y=160+i//2*405
        d.text(x,y,title,24,weight=700)
        d.rect(x+25,y+38,270,210,'#eef4f4',INK,2)
        if kind in ['entry','internal']:
            d.line((x+270,y+50),(x+270,y+248),BLUE if kind=='entry' else ORANGE,3)
            d.text(x+159,y+144,'宽 / 高待表',18,anchor='middle')
        elif kind=='window':
            d.rect(x+45,y+65,225,145,'#ddecf1',BLUE,3);d.text(x+158,y+145,'分格待表',18,anchor='middle')
        else:
            d.line((x+45,y+177),(x+270,y+177),GRAY,3,'10 7');d.text(x+158,y+132,'不新增封窗',18,anchor='middle')
        d.text(x+332,y+72,status,18,BLUE if kind in ['entry','window'] else ORANGE,weight=700)
        d.wrap(x+332,y+114,note,width=365,size=18)
        d.text(x,y+297,'依据：审核平面编号及W01原始图面。',16,GRAY)
        d.text(x,y+328,'此页图形为核对符号，不承诺材质、尺寸与供货范围。',15,GRAY)
    return d.end()


def header(title,kicker='PHMT / DRAWING AUDIT'):
    return f'<div class="page-header"><span>{kicker}</span><h2>{escape(title)}</h2></div>'


def sheet(title,body,cls='',subtitle=''):
    return f'<section class="sheet {cls}" data-title="{escape(title)}">{header(title)}'+(f'<p class="subtitle">{escape(subtitle)}</p>' if subtitle else '')+body+'</section>'


def table(headers,rows,cls=''):
    return '<table class="'+cls+'"><thead><tr>'+''.join('<th>'+escape(x)+'</th>' for x in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(x)+'</td>' for x in row)+'</tr>' for row in rows)+'</tbody></table>'


def build():
    data=json.loads((LIB/'review-data.json').read_text(encoding='utf-8'))
    write(LIB/'review-data.json',json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    for s in data['sources']:
        assert hashlib.sha256((LIB/s['file']).read_bytes()).hexdigest()==s['sha256']
    drawings=[]
    for p in data['plans']:
        for suffix,content in [('plan',reviewed_plan(p)),('plan-mirror',reviewed_plan(p,True)),('structure',black_overlay(p)),('facades',facades(p)),('window-detail',detail(p)),('door-types',typical_doors(p))]:
            file=f'drawings/{p["id"]}-{suffix}.svg';write(LIB/file,content);drawings.append(file)
    data['drawings']=drawings
    pages=[]
    summary=table(['户型','原件','改动外窗','编号门窗','结构待核组'],[[p['id']+' '+p['family'],'W01 p'+str(p['page']),'客厅东西侧' if p['id']=='A' else '主卧南侧',str(len(p['windows']))+'窗 / '+str(len(p['doors']))+'洞口',str(len(p['black_groups']))+'组（未确认承重）'] for p in data['plans']])
    pages.append(sheet('三户型图纸复审与建筑交付核对',f'<p class="lead">原始资料 · 审核平面 · 结构待核标记 · 四向立面 · 门窗清单</p>{summary}<div class="two"><div><h3>本次审核结论</h3><p>重新逐项核对A、B、C，建立38个门窗/洞口编号、31组原图实黑标记。补回C餐厅北窗，修正C北端尺寸链定位，并将门洞与已装门扇分开。</p><h3>范围</h3><p>采用2025外窗公示和既有建筑门窗。生活阳台与南北设备平台不新增封窗；2026选项不作为本次交付依据。</p></div><div><h3>三个关键边界</h3><p>承重属性：缺结构图，S标记只转录实黑；未确认不等于无承重墙。</p><p>开发商交付：蓝色项为建筑门窗核对项，材质、尺寸、性能与合同供货范围尚未取得。</p><p>A当前去墙落地窗是用户修订；原公示900mm内衬墙文字保留原样，两者不混作开发商承诺。</p></div></div><div class="callout">报告是资料复核和交付沟通底稿。附录含完整15页W01及3份销售图；无私人合同或未脱敏个人资料。</div>', 'cover'))
    sources=table(['编号','原始资料','属性与采用范围'],[[s['id'],f'<a href="{s["file"]}">{escape(s["title"])}</a>',escape(s['level'])] for s in data['sources']])
    pages.append(sheet('证据层级与原始资料目录',sources+'<div class="two"><div><h3>本报告原始资料</h3><p>W01为15页开发商署名公示附件的社区转载；本地PDF仅清理元数据，保留原图和正文。H01/H02/H03为平台转载销售图，家具和宣传排版不作为结构依据。</p><h3>可直接定位</h3><p>W01第1页：变更总述及批复条件；第2—7页：各楼外墙效果及细部；第8—10页：A/B/C外窗前后；第11页：机房；第12—15页：入口雨棚。</p></div><div><h3>本轮补查受限</h3><p>资料站tid11（材料做法）、tid13（1—4幢详细设计图）、tid14（招标文件）均返回未登录无权限，未取得附件。未把HTTP200误记为取得正文。</p><h3>未取得的批准资料</h3><p>结构施工图、门窗表、完整交付标准、规划变更批复、竣工外窗节点。报告中的“应核对项”不是替开发商确认已承诺规格。</p></div></div><p class="footnote">原件逐字节来源及SHA256见review-data.json；公开下载包随附原件，不依赖外部链接才能阅读。</p>'))
    issue_rows=[[x['id'],x['topic'],x['finding'],x['action']] for x in data['issues'][:4]]
    pages.append(sheet('审核发现与改正记录（1）',table(['编号','主题','发现','本次处理'],issue_rows)+'<div class="callout">修正后的图保留门窗W/D编号及实黑S编号。未将当前模型的2200mm窗顶或3000mm层高写成已核实的开发商尺寸。</div>'))
    pages.append(sheet('审核发现与改正记录（2）',table(['编号','主题','发现','本次处理'],[[x['id'],x['topic'],x['finding'],x['action']] for x in data['issues'][4:]])+'<div class="callout">本报告以W01图向为编号基准，镜像图单独导出。销售C图左右与W01不同，不直接叠在同一方向作尺寸依据。</div>'))
    for p in data['plans']:
        id=p['id'];sales=next(s for s in data['sources'] if s['id']=='H0'+str('ABC'.index(id)+1));src=next((LIB/'images').glob(id+'-source-plan.*'))
        pages.append(sheet(id+' · 原始平面与销售图对照',f'<div class="two source-comparison"><figure><img src="images/{src.name}"/><figcaption>W01第{p["page"]}页嵌入原始平面，未覆盖改画</figcaption></figure><figure><img src="{sales["file"]}"/><figcaption>{sales["id"]}销售原图（平台转载）；以原件保留其图向</figcaption></figure></div><p>本轮以W01平面审线，销售图核对命名和房间关系。套内家具、镜像和宣传着色不作门窗交付或结构依据。</p>'))
        pages.append(sheet(id+' · 审核后平面与门窗编号',f'<img class="drawing" src="drawings/{id}-plan.svg"/>','drawing-sheet'))
        pages.append(sheet(id+' · 承重/结构待核标记',f'<img class="drawing" src="drawings/{id}-structure.svg"/>','drawing-sheet'))
        pages.append(sheet(id+' · 改动窗原始立面与当前方案',f'<img class="drawing" src="drawings/{id}-window-detail.svg"/>','drawing-sheet'))
        pages.append(sheet(id+' · 四向外立面位置展开',f'<img class="drawing" src="drawings/{id}-facades.svg"/>','drawing-sheet'))
        pages.append(sheet(id+' · 门窗典型立面及交付范围',f'<img class="drawing" src="drawings/{id}-door-types.svg"/>','drawing-sheet'))
        schedule=[]
        for w in p['windows']:
            schedule.append([w['id'],w['name'],'公示变更窗' if w['changed'] else '原图既有窗','外窗系统为建筑交付核对项；W01 p'+str(p['page']), '窗高宽/分格/玻璃/开启/防渗节点待表'])
        for door in p['doors']:
            schedule.append([door['id'],door['name'],door['evidence'],door['delivery'],'净尺寸、门型及安装责任待开发商书面确认'])
        pages.append(sheet(id+' · 开发商门窗逐项核对表',table(['编号','位置','原图能确认','交付核对口径','尚待确认'],schedule,'compact')+f'<p class="footnote">共{len(schedule)}项。编号与审核平面/各向立面一致；原图画出门扇也不能单独证明合同供货范围。“套内洞口”不自动加入成品门供货清单。</p>'))
    checks=[['结构','结构平面、墙柱表、结构变更','S01等实黑对应是否剪力墙/柱；门洞边界与可改范围'],['建筑外窗','批准建筑门窗表、深化及竣工节点','W编号位置、净宽高、开启扇、框材/玻璃/五金、密封排水及安装责任'],['入户门','门表、合同交付清单','入户门扇/框、等级、门锁五金、门槛、防火与防盗要求'],['套内门','交付标准、室内装修做法','卧室/书房/厨卫/储藏间是留洞口、门框还是整套门；材料与由谁安装'],['生活阳台','原始门窗表、节点及交付清单','通口是否应装推拉门或其他围护；栏杆高度材质、安全玻璃节点'],['设备平台','建筑/机电平面及平台围护节点','原开放栏杆/矮墙、检修进入方式、排水与设备安装；不把未来封窗纳入'],['A去墙修订','设计/规划变更及安全节点','原900mm内衬墙与当前去墙方案冲突；由开发商确认最终获批做法'],['尺寸与镜像','所在楼栋/门牌/楼层施工图','标准层高和净高分别标注、完整窗高、窗台高度、图向与镜像对应']]
    pages.append(sheet('交付核验资料清单与现场记录表',table(['核验对象','需要开发商提供','核对内容'],checks)+'<p class="footnote">现场记录建议：编号／图纸版本／实测值／照片号／开发商书面答复／未闭合事项。本报告尚未现场测量，不填“已符合”。</p>'))
    pages.append(sheet('审核结论与原件附录导航',f'<div class="two"><div><h3>已完成</h3><p>三户型原始图面重新审线；38项门窗/洞口与31组实黑部位编号；四向外立面位置示意、改窗前后原立面、内侧示意和门窗典型立面均纳入。</p><p>C新增餐厅北窗、左纵链恢复2600/3100/3500/700；门洞与成品门分开。A原资料与当前用户修订分开。</p><h3>尚不能出结论</h3><p>承重性质、完整交付规格、正式批准及竣工节点。未把厚墙、模型参数、社区投票当作这些结论的替代物。</p></div><div><h3>附录A：完整W01（15页）</h3><p>原始公示方案的全部页，不只节选改窗页；可看外墙、分楼效果、材料细部、窗改、机房及雨棚。</p><h3>附录B：销售原图（3页）</h3><p>H01=A，H02=B，H03=C。原图全幅保留，便于与审核图对照。原图版权归原权利人。</p><h3>数据与单图下载</h3><p>review-data.json记录原图像素边界、手工审线、实黑块、门窗编号和来源哈希。6张审核平面含镜像及其余专题图均提供SVG/PNG。</p></div></div><div class="callout">开发商交付责任以批准图、合同及正式变更为据。本报告把已见图面与待确认事项列清，供你检查、反馈和逐项问询。</div>'))
    core_count=len(pages)
    for i,page in enumerate(pages):
        pages[i]=page.replace('</section>',f'<footer>璞荟铭庭三户型资料复审 · 2026-12-01 · {i+1} / {core_count+18}</footer></section>')
    template=(ROOT/'scripts/plan_review.template.html').read_text(encoding='utf-8')
    # The same authored report is used for both browser reading and PDF export.
    report=template.replace('@@PAGES@@',''.join(pages)).replace('@@TOTAL@@',str(core_count+18))
    write(LIB/'index.html',report)
    data['report']={'corePages':core_count,'sourceAppendixPages':18,'totalPages':core_count+18,'drawings':len(drawings),'openingCount':38,'blackGroupCount':31,'confirmedBearingConclusion':False}
    write(LIB/'manifest.json',json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    with (LIB/'door-window-schedule.csv').open('w',encoding='utf-8-sig',newline='') as out:
        writer=csv.writer(out,lineterminator='\n');writer.writerow(['户型','编号','名称','类别','原图依据','交付核对口径','待确认'])
        for p in data['plans']:
            for w in p['windows']:writer.writerow([p['id'],w['id'],w['name'],'外窗',w['evidence'],w['delivery'],w['confirmation']])
            for door in p['doors']:writer.writerow([p['id'],door['id'],door['name'],door['kind'],door['evidence'],door['delivery'],'合同交付范围、净宽高、材料及安装责任'])
    lines=['# A/B/C三户型图纸复审与建筑交付核对报告','',f'[图文报告](index.html) · [{core_count+18}页完整PDF](plan-review.pdf) · [原件/图纸/目录包](plan-review-reviewed.zip) · [门窗CSV](door-window-schedule.csv) · [审核数据与来源](review-data.json)','', '2026-12-01。原始资料、审核平面、实黑结构待核标记、四向外立面位置展开、改窗前后立面及门窗交付核对表统一编号。','', '## 结论','', '- 38项门窗/洞口、31组原图实黑区域。没有结构施工图，不确认任何一组为已鉴定承重墙；未确认不等于无承重墙。','- 门窗表按建筑外窗/入户门、阳台通口、套内门洞分别列交付核对项，不用模型中的门型推断开发商供货责任。','- C补回餐厅北窗；左侧纵向尺寸链2600/3100/3500/700按原件保留。','- A原公示900mm内衬墙与当前用户去墙修订分开；模型窗顶约2200mm和层高3000mm不是开发商标注尺寸。','- 不采用生活阳台/设备平台未来封窗，保留开放围护。','']
    for p in data['plans']:
        lines += [f'## {p["id"]} · {p["family"]}','',f'[审核平面](drawings/{p["id"]}-plan.svg) · [镜像](drawings/{p["id"]}-plan-mirror.svg) · [实黑待核图](drawings/{p["id"]}-structure.svg) · [四向立面](drawings/{p["id"]}-facades.svg) · [改窗立面](drawings/{p["id"]}-window-detail.svg) · [门窗典型立面](drawings/{p["id"]}-door-types.svg)','']
    lines += ['## 审核记录','']+[f'- **{x["id"]} {x["topic"]}**：{x["finding"]} {x["action"]}' for x in data['issues']]
    lines += ['','## 原始资料','']+[f'- [{s["id"]} {s["title"]}]({s["file"]})：{s["level"]}；[来源页]({s["url"]})；SHA256 `{s["sha256"]}`。' for s in data['sources']]
    lines += ['','## 待补','']+['- '+x for x in data['missing']]+['','本轮设计/材料帖11、13、14均要求登录，附件未取得。原始W01和销售图在报告附录全幅保留，无私人合同或未脱敏个人字段。报告只改资料，不改3D模型、建筑墙线或烘焙。','', '重建：`python scripts/build_plan_review.py` → `node scripts/export-plan-review.cjs` → `python scripts/build_plan_review.py --finalize`。']
    write(LIB/'README.md',current_atlas_readme('\n'.join(lines)+'\n'))
    print(json.dumps(data['report']))


def finalize():
    data=json.loads((LIB/'manifest.json').read_text(encoding='utf-8'))
    core=PdfReader(LIB/'report-core.pdf')
    assert len(core.pages)==data['report']['corePages']
    writer=PdfWriter();writer.append(core,import_outline=False)
    for i,title in enumerate(['审核结论','来源与证据','发现记录1','发现记录2']):writer.add_outline_item(title,i)
    for i,p in enumerate(data['plans']):
        start=4+i*7;parent=writer.add_outline_item(p['id']+' '+p['family'],start)
        for j,label in enumerate(['原始资料','审核平面','结构待核','改动窗立面','四向立面','门窗典型立面','交付核对表']):writer.add_outline_item(label,start+j,parent=parent)
    writer.add_outline_item('交付核验清单',25);writer.add_outline_item('结论与附录',26)
    start=len(writer.pages);writer.add_outline_item('附录A · 完整W01原始15页',start)
    writer.append(LIB/data['sources'][0]['file'],import_outline=False)
    for s in data['sources'][1:]:
        out=io.BytesIO();c=canvas.Canvas(out,pagesize=(842,595),pageCompression=1,invariant=1)
        with Image.open(LIB/s['file']) as im:iw,ih=im.size
        scale=min(805/iw,547/ih);c.drawImage(ImageReader(str(LIB/s['file'])),(842-iw*scale)/2,24+(547-ih*scale)/2,iw*scale,ih*scale)
        c.setFont('Helvetica',9);c.drawString(20,580,s['id']+' / Original sales image / unmodified');c.showPage();c.save();out.seek(0)
        writer.add_outline_item('附录B · '+s['id']+'销售原图',len(writer.pages));writer.append(PdfReader(out),import_outline=False)
    writer.add_metadata({'/Title':'璞荟铭庭A/B/C户型图纸复审与交付核对报告','/Author':'PHMT Reference Library','/Subject':'原件、审核平面、结构待核标记、门窗立面及交付清单'})
    assert len(writer.pages)==data['report']['totalPages']
    buf=io.BytesIO();writer.write(buf);(LIB/'plan-review.pdf').write_bytes(buf.getvalue())
    # Core export is an intermediate, never a second user-facing report.
    corefile=LIB/'report-core.pdf';work=ROOT/'work/plan-audit-20261201';work.mkdir(exist_ok=True);shutil.copyfile(corefile,work/'report-core.pdf');corefile.unlink()
    files=sorted(p for p in LIB.rglob('*') if p.is_file() and p.name not in ['assets.sha256.json','plan-review-reviewed.zip'])
    hashes={p.relative_to(LIB).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    write(LIB/'assets.sha256.json',json.dumps(hashes,ensure_ascii=False,indent=2)+'\n')
    with zipfile.ZipFile(LIB/'plan-review-reviewed.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in files+[LIB/'assets.sha256.json']:
            info=zipfile.ZipInfo('plan-review-20261201/'+p.relative_to(LIB).as_posix(),(2026,12,1,0,0,0));z.writestr(info,p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
    shutil.copytree(LIB,PUBLIC,dirs_exist_ok=True)
    print(json.dumps({'resources':len(files)+2,'pdfPages':len(writer.pages),'pdfBytes':(LIB/'plan-review.pdf').stat().st_size,'zipBytes':(LIB/'plan-review-reviewed.zip').stat().st_size}))


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--finalize',action='store_true')
    if parser.parse_args().finalize:finalize()
    else:build()

"""Draft a review atlas directly from the user supplied standard-floor CAD.

The public DXF is a dependency-only copy of the placed sheets, without unused
title blocks or DWG history. Source linework is never replaced by model plans.
Functional colours and labels are separately editable SVG groups.
"""
from pathlib import Path
from html import escape as E
import argparse,collections,hashlib,json,math,re,shutil,zipfile
import xml.etree.ElementTree as ET
import ezdxf
from ezdxf import bbox,disassemble
from ezdxf.math import BoundingBox2d,Vec3
from ezdxf.addons.drawing import RenderContext,Frontend,svg,layout,config

ROOT=Path(__file__).resolve().parents[1]
NAME='standard-floor-cad-20261207'
LIB=ROOT/'references/phmt'/NAME
PUBLIC=ROOT/'docs/library'/NAME
URL='https://aimspike.github.io/HangZhouPHMT/preview/main/library/'+NAME+'/'
PALETTE={
 'living':('#f5e7cb','客厅 / 餐厅'), 'bedroom':('#dce9f6','卧室'),
 'study':('#e9e1f3','书房'), 'wet':('#d9eeeb','厨房 / 卫生间'),
 'storage':('#efdfdb','储藏'), 'circulation':('#eceef1','玄关 / 过道'),
 'outdoor':('#e4efd6','开放阳台'), 'equipment':('#f1eecf','设备平台'),
 'public':('#e2e6e9','楼梯 / 电梯 / 公共交通')}
INK='#25343c';MUTED='#64747c';LINE='#d1d9dd'

def write(p,t):
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(t,encoding='utf8',newline='\n')
def js(p,o):write(p,json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def text(x,y,s,size=17,color=INK,anchor='start',weight=400,role='annotation',extra=''):
    return f'<text x="{x:.3f}" y="{y:.3f}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}" data-role="{role}" {extra}>{E(s)}</text>'
def line(a,b,color=LINE,width=1):return f'<path d="M{a[0]},{a[1]}L{b[0]},{b[1]}" stroke="{color}" stroke-width="{width}" fill="none"/>'
def polygon(points,fill,extra=''):
    return '<polygon points="'+' '.join(f'{x:.3f},{y:.3f}' for x,y in points)+f'" fill="{fill}" stroke="none" {extra}/>'
def frame(title,code,subtitle):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1100" viewBox="0 0 1600 1100" role="img"><title>{E(title)}</title>',
      '<style>text{font-family:"Microsoft YaHei","SimHei",sans-serif}path,polygon{stroke-linejoin:miter;stroke-linecap:butt}</style>',
      '<rect width="1600" height="1100" fill="white"/><rect x="24" y="24" width="1552" height="1052" fill="none" stroke="#25343c" stroke-width="1.5"/>',
      text(52,54,'PHMT  /  标准层 CAD 复核图册',15,MUTED),text(52,99,title,29,weight=600,role='title'),
      text(1548,57,code,24,anchor='end',weight=600),text(1548,92,'REVIEW.01  ·  2026.12.07',13,MUTED,anchor='end'),
      line((24,120),(1576,120),INK,1.2),text(52,151,subtitle,15,MUTED),
      line((1195,177),(1195,935)),line((24,960),(1576,960),INK,1.2),line((24,1020),(1576,1020)),
      text(52,988,'项目  璞荟铭庭 · 浦乐单元 R21-21a 地块',15),
      text(52,1010,'依据用户提供 CAD 整理；功能配色为阅图辅助，不作面积或交付规格证明。',13,MUTED),
      text(52,1045,'来源',12,MUTED),f'<a href="{URL}s/CAD-01.html">'+text(100,1045,'CAD-01',14,'#237c9d')+'</a>',
      text(210,1045,'原设计署名：浙江建院建筑规划设计院',13,MUTED),
      text(52,1068,'可编辑 SVG · 原图线位 / 独立分区底色 / 独立文字标注',13,MUTED),
      text(1240,988,'审核版  /  非竣工认定',19,weight=600),text(1240,1010,'未替换三维模型与既有烘焙',13,MUTED),
      text(1240,1045,code+'  /  01',18,weight=600),text(1240,1068,'2026-12-07',14,MUTED)]
def note(parts,y,title,lines):
    parts.extend([text(1225,y,title,20,weight=600),line((1225,y+14),(1540,y+14))]);y+=47
    for s in lines:
        # Fixed narrow notes column; no automatic text outside this column.
        words=[];word='';used=0
        for ch in s:
            width=16*(.56 if ord(ch)<128 else 1)
            if used+width>305 and word:words.append(word);word='';used=0
            word+=ch;used+=width
        if word:words.append(word)
        for w in words:parts.append(text(1225,y,w,16,MUTED));y+=26
        y+=10
    return y+20
def legend(parts,x=75,y=235,compact=False):
    parts.append(text(x,y-28,'功能分区',18,weight=600))
    for key,(color,title) in PALETTE.items():
        if key=='public' and not compact:continue
        parts.append(f'<rect x="{x}" y="{y-14}" width="23" height="16" rx="2" fill="{color}" stroke="#b9c4c9" stroke-width=".6"/>')
        parts.append(text(x+35,y,title,14,MUTED));y+=compact and 29 or 34
    return y

def source_appearance(e,p):
    l=p.layer
    if l in ['A-FURN','A-FIXT-KITN','A-FIXT-TOLT','A-EQPM-MECH'] or 'COMM-EQPM' in l:
        p.is_visible=False;return
    if 'WIND' in l or 'GLAZ' in l:p.color='#277796';p.lineweight=.18
    elif 'GRID' in l:p.color='#73858f';p.lineweight=.10
    elif 'DIM' in l:p.color='#52646f';p.lineweight=.10
    elif l in ['A-HRAL','A-ELEV-THIN']:p.color='#628572';p.lineweight=.10
    elif 'HATCH' in l:p.color='#303c43';p.lineweight=.10
    elif l=='A-WALL':p.color='#34454f';p.lineweight=.28
    elif l in ['A-STRS','A-EVTR']:p.color='#596c77';p.lineweight=.14
    else:p.color='#52616b';p.lineweight=.13
    # CAD custom linetypes on outline glyphs make numerals appear broken when
    # rendered by ezdxf. Display text/axes continuously, without changing DXF.
    if 'TEXT' in l or 'DIMS' in l or e.dxftype() in ['TEXT','MTEXT','ATTRIB']:
        p.linetype_name='CONTINUOUS';p.linetype_pattern=()

def inline_svg(out):
    # Explicit paint attributes work in browsers and independent PDF renderers.
    for name,style in re.findall(r'\.([A-Z0-9]+) \{([^}]+)\}',out):
        attrs=' '.join(f'{k.strip()}="{v.strip()}"' for part in style.split(';') if ':' in part for k,v in [part.split(':',1)] if not(k.strip()=='stroke-width' and v.strip()=='none'))
        out=out.replace(f'class="{name}"',attrs)
    root=ET.fromstring(out)
    return ''.join(ET.tostring(c,encoding='unicode') for c in root if not(c.tag.endswith('defs') or c.tag.endswith('rect')))

def render_raw(doc,entities,bounds=None,review=True,apartment=False):
    if bounds is None:
        bb=bbox.extents(entities,fast=True);bounds=[bb.extmin.x,bb.extmin.y,bb.extmax.x,bb.extmax.y]
    x0,y0,x1,y1=bounds;w=x1-x0;h=y1-y0
    ctx=RenderContext(doc);ctx.current_layout_properties.set_colors('#ffffff')
    back=svg.SVGBackend();cfg=config.Configuration(background_policy=config.BackgroundPolicy.WHITE,color_policy=config.ColorPolicy.COLOR if review else config.ColorPolicy.BLACK,lineweight_scaling=1.0,min_lineweight=.06,max_flattening_distance=.05)
    front=Frontend(ctx,back,config=cfg);front.set_background('#ffffff')
    if review:front.push_property_override_function(source_appearance)
    if apartment:
        def hide_apt_annotations(e,p):
            if 'GRID' in p.layer or p.layer in ['A-ANNO-SYMB','A-ANNO-TEXT','A-ANNO-DIMS','C-ANNO-KEYP']:p.is_visible=False
        front.push_property_override_function(hide_apt_annotations)
    front.draw_entities(entities)
    out=back.get_string(layout.Page(w/50,h/50),settings=layout.Settings(output_coordinate_space=max(w,h),min_stroke_width=.045,max_stroke_width=.003),render_box=BoundingBox2d([(x0,y0),(x1,y1)]))
    return inline_svg(out),bounds

def world_mapper(ref,target):
    inv=ref.matrix44();inv.inverse();mat=target.matrix44();origin=Vec3(ref.dxf.insert)
    return lambda xy:mat.transform(inv.transform(origin+Vec3(xy[0],xy[1],0)))
def make_regions(data,ref,target):
    tf=world_mapper(ref,target)
    return [(kind,name,[(tf(p).x,tf(p).y) for p in points],(tf(label).x,tf(label).y)) for kind,name,points,label in data['regions']]
def nested_plot(raw,bounds,regions,box,clip=None,building=False,unit_labels=None,axis_dims=None):
    x0,y0,x1,y1=bounds;w=x1-x0;h=y1-y0
    x,y,bw,bh=box;s=min(bw/w,bh/h);ww=w*s;hh=h*s;xx=x+(bw-ww)/2;yy=y+(bh-hh)/2
    to=lambda xy:(xy[0]-x0,y1-xy[1])
    parts=[f'<svg x="{xx:.3f}" y="{yy:.3f}" width="{ww:.3f}" height="{hh:.3f}" viewBox="0 0 {w:.3f} {h:.3f}" data-role="plan" data-source="CAD-01">']
    if clip:
        parts+=['<defs><clipPath id="apt-boundary">'+polygon([to(p) for p in clip],'white')+'</clipPath></defs>','<g clip-path="url(#apt-boundary)">']
    parts.append('<g id="function-colours" data-layer="功能分区底色">')
    for kind,name,poly,label in regions:parts.append(polygon([to(p) for p in poly],PALETTE[kind][0],f'data-region="{E(name)}"'))
    parts+=['</g>','<g id="cad-linework" data-layer="原CAD墙柱门窗及轴线尺寸">',raw,'</g>']
    if clip:parts.append('</g>')
    parts.append('<g id="room-labels" data-layer="新增房间标注">')
    for kind,name,poly,label in regions:
        tx,ty=to(label);pw=max(p[0] for p in poly)-min(p[0] for p in poly);ph=max(p[1] for p in poly)-min(p[1] for p in poly)
        sz=building and 360 or 255
        short=name
        if building:short={'餐厅 / 玄关':'餐厅','生活阳台':'阳台','设备平台':'设备台'}.get(name,name)
        vertical=kind=='equipment' and pw<1100
        if vertical:short='设备台';sz=building and 230 or 200
        elif kind=='equipment':sz=building and 225 or 200
        if building and kind=='storage':
            sz=280;short='储藏'
            centre=(min(p[0] for p in poly)+max(p[0] for p in poly))/2
            tx+=200 if label[0]>centre else -200
        attrs='dominant-baseline="central" data-functional-label="true"'
        if vertical:attrs+=' writing-mode="vertical-rl"'
        parts.append(text(tx,ty,short,sz,'#344750','middle',500,role='room',extra=attrs))
    if unit_labels:
        for tx,ty,label in unit_labels:
            tx,ty=to((tx,ty));parts.append(text(tx,ty,label,420,'#253f50','middle',600,role='unit',extra='dominant-baseline="central"'))
    parts.append('</g>')
    if axis_dims:
        parts.append('<g id="source-axis-dimensions" data-layer="整层轴距摘录非净尺寸">')
        aa,bb,cc,dd=axis_dims
        ax,bx=sorted([aa[0]-x0,bb[0]-x0]);cy,dy=sorted([y1-cc[1],y1-dd[1]])
        hy=420;vx=430;sw=14;col='#596d79'
        parts.extend([line((ax,hy),(bx,hy),col,sw),line((ax,hy-80),(ax,hy+80),col,sw),line((bx,hy-80),(bx,hy+80),col,sw),
          text((ax+bx)/2,hy-75,str(round(bx-ax)),240,col,'middle',role='dimension'),
          line((vx,cy),(vx,dy),col,sw),line((vx-80,cy),(vx+80,cy),col,sw),line((vx-80,dy),(vx+80,dy),col,sw),
          text(vx-85,(cy+dy)/2,str(round(dy-cy)),240,col,'middle',role='dimension',extra=f'transform="rotate(-90,{vx-85},{(cy+dy)/2})"')])
        parts.append('</g>')
    parts.append('</svg>')
    return ''.join(parts),dict(x=xx,y=yy,width=ww,height=hh,sourceBounds=bounds,pixelsPerSourceUnit=s)

CSS='''*{box-sizing:border-box}body{margin:0;background:#edf1f3;color:#25343c;font-family:"Microsoft YaHei",sans-serif}header,nav,main,footer{max-width:1280px;margin:auto;padding:22px 28px}header{padding-top:40px}h1{margin:10px 0;font-size:32px}h2{font-size:23px}p{line-height:1.75}small,.muted{color:#64747c}a{color:#176e90}nav{display:flex;flex-wrap:wrap;gap:12px 22px;border-top:1px solid #ced8de;border-bottom:1px solid #ced8de}section,.card,.notice{background:white;border:1px solid #d3dde2;border-radius:10px;padding:22px;margin-bottom:22px}.notice{border-left:5px solid #ae8244}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}.grid .card{margin:0}.sheet img{display:block;width:100%;height:auto;background:white}.links{display:flex;flex-wrap:wrap;gap:18px}.table-wrap{overflow:auto}table{border-collapse:collapse;width:100%}td,th{text-align:left;border-bottom:1px solid #dce3e7;padding:12px;vertical-align:top}code{overflow-wrap:anywhere}footer{font-size:13px;color:#64747c}@media(max-width:700px){.grid{grid-template-columns:1fr}header,nav,main,footer{padding:18px}h1{font-size:26px}}'''
def shell(title,body):return '<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+E(title)+'</title><style>'+CSS+'</style>'+body+'</html>'

def build():
    data=json.loads((LIB/'drawing-data.json').read_text(encoding='utf8'));record=json.loads((LIB/'source-record.json').read_text(encoding='utf8'))
    doc=ezdxf.readfile(LIB/data['source'])
    for st in doc.styles:st.dxf.font='simhei.ttf';st.dxf.bigfont=''
    inserts=list(doc.modelspace().query('INSERT'));cache=bbox.Cache();building_data={};plates=[]
    for b in data['buildings']:
        lo,hi=b['xRange'];roots=[];placed=[];sheet=[]
        for e in doc.modelspace():
            bb=bbox.extents([e],fast=True,cache=cache)
            if not bb.has_data or not lo<bb.center.x<hi:continue
            sheet.append(e)
            if e.dxftype()=='INSERT' and e.dxf.name=='*U150':continue
            if e.dxftype()=='TEXT':continue
            if e.dxf.layer=='DIM_SYMB' and bb.center.y<362000:continue
            roots.append(e)
            if e.dxftype()=='INSERT' and e.dxf.name.startswith('户型'):placed.append(e)
        raw,bounds=render_raw(doc,roots);building_data[b['number']]=(roots,placed,raw,bounds)
        full,full_bounds=render_raw(doc,sheet,review=False)
        fw=full_bounds[2]-full_bounds[0];fh=full_bounds[3]-full_bounds[1]
        write(LIB/f'sources/CAD-01-sheet-{b["number"]}.svg',f'<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1132" viewBox="0 0 {fw} {fh}"><title>CAD-01 原图{b["number"]}# {E(b["floors"])}平面 {b["sheet"]}</title><rect width="{fw}" height="{fh}" fill="white"/>'+full+'</svg>')
    refs={}
    for k,t in data['types'].items():
        refs[k]=min((i for i in inserts if i.dxf.name==t['sourceBlock']),key=lambda i:(Vec3(i.dxf.insert)-Vec3(t['referenceInsert'])).magnitude)
    for k,t in data['types'].items():
        ref=refs[k]
        candidates=sorted([i for i in building_data[t['sourceBuilding']][1] if i.dxf.name==t['sourceBlock']],key=lambda i:i.dxf.insert.x)
        assert len(candidates)==2
        for side,target in zip(['W','E'],candidates):
            code=f'U-{k}-{side}';side_zh='西侧原块' if side=='W' else '东侧镜像块'
            title=t['title']+' · '+side_zh
            tf=world_mapper(ref,target);clip=[(tf(p).x,tf(p).y) for p in t['footprint']]
            bounds=[min(p[0] for p in clip)-950,min(p[1] for p in clip)-550,max(p[0] for p in clip)+500,max(p[1] for p in clip)+900]
            raw,_=render_raw(doc,building_data[t['sourceBuilding']][0],bounds,apartment=True)
            regions=make_regions(t,ref,target)
            parts=frame(title,code,'CAD 原线位直接转出  /  功能分区辅助阅读  /  图向按原图，不新增指北针')
            legend(parts)
            axes={'A':(100,6300,100,12600),'B':(100,9700,100,8700),'C':(200,6300,-400,9500)}[k]
            ax0,ax1,ay0,ay1=axes
            axis_dims=[(tf(p).x,tf(p).y) for p in [(ax0,ay1),(ax1,ay1),(ax0,ay0),(ax0,ay1)]]
            plot,placement=nested_plot(raw,bounds,regions,(320,185,840,745),clip,axis_dims=axis_dims)
            parts.append(plot)
            y=note(parts,215,'来源对应',[f'原块：{t["sourceBlock"]}',f'摘自原图 {t["sourceBuilding"]}# 标准层。','东西按本图图向命名；不表示最终门牌。'])
            y=note(parts,y,'本图表达',['墙柱、门窗沿原CAD坐标。',f'摘录总轴距 {ax1-ax0} × {ay1-ay0} mm，非房间净尺寸。','家具、设备细线收起，原图从来源页查阅。','底色区分功能，不作面积边界。'])
            note(parts,y,'审核边界',['原件版次、盖章与竣工状态未核。','承重性质须结合结构图。','未将2025窗改或用户装修修订写回本CAD。'])
            # Scale is tied to the actual SVG placement, not a screenshot.
            s=placement['pixelsPerSourceUnit'];sx=360;sy=923
            parts.extend([line((sx,sy),(sx+2000*s,sy),INK,2),line((sx,sy-6),(sx,sy+6),INK),line((sx+1000*s,sy-4),(sx+1000*s,sy+4),INK),line((sx+2000*s,sy-6),(sx+2000*s,sy+6),INK),text(sx+2000*s+15,sy+5,'2 m · 毫米口径',12,MUTED)])
            write(LIB/f'drawings/{code}.svg',''.join(parts)+'</svg>')
            plates.append(dict(code=code,title=title,kind='apartment',family=k,side=side,sourceBlock=t['sourceBlock'],sourceBuilding=t['sourceBuilding'],sourceOriginalHandle=t['sourceOriginalHandle'],sourceInsert=list(target.dxf.insert),sourceMatrix=list(target.matrix44()),axisExtentMm=[ax1-ax0,ay1-ay0],axisDimensionBasis='摘录整层原轴线链的本户型跨度，非全部外轮廓尺寸/房间净尺寸',placement=placement))
    for b in data['buildings']:
        number=b['number'];roots,placed,raw,bounds=building_data[number];regions=[];unit_labels=[];unitmap=[]
        for target in sorted(placed,key=lambda i:i.dxf.insert.x):
            k=next(k for k,t in data['types'].items() if t['sourceBlock']==target.dxf.name);t=data['types'][k]
            mapped=make_regions(t,refs[k],target);regions+=mapped
            is_w=target.dxf.xscale>0;side='西' if is_w else '东'
            room=next(r for r in mapped if r[1] in ['客厅','客餐厅']);lx,ly=room[3]
            unit_labels.append((lx,ly+700,f'{k} · {side}'))
            unitmap.append(dict(family=k,side=side,sourceBlock=target.dxf.name,insert=list(target.dxf.insert)))
        # Shade actual stair/elevator circulation bands, keeping the two open
        # light wells clear. No rectangle across the full core bounding box.
        core=next(i for i in roots if i.dxftype()=='INSERT' and i.dxf.name.startswith('核心筒'))
        cb=bbox.extents([core],fast=True);cx=(cb.extmin.x+cb.extmax.x)/2;top=cb.extmax.y
        pubpoly=[(cx-3800,top),(cx+3800,top),(cx+3800,top-5400),(cx+cb.size.x/2,top-5400),(cx+cb.size.x/2,top-9000),(cx-cb.size.x/2,top-9000),(cx-cb.size.x/2,top-5400),(cx-3800,top-5400)]
        regions.insert(0,('public','公共交通',pubpoly,(cx,top-6750)))
        parts=frame(f'原图 {number}# · {b["floors"]}平面',f'B-{number}',f'原图号 {b["sheet"]}  /  轴线与尺寸按CAD保留  /  楼号为原图标识，最终门牌另核')
        plot,placement=nested_plot(raw,bounds,regions,(48,182,1115,745),building=True,unit_labels=unit_labels);parts.append(plot)
        y=note(parts,211,'图面组成',[f'原图范围：{b["floors"]}。',f'原图号：{b["sheet"]}。',f'轴线总尺寸：{b["dimensionExtentMm"][0]} × {b["dimensionExtentMm"][1]} mm。'])
        y=note(parts,y,'户型分布',['A 为原90-A，对应89A。','B 为原90-B，对应89B。','C 为原65-A，对应65C。','西 / 东指原图左右；不推定户号。'])
        # Compact, outside the drawing content.
        legend(parts,1225,y+25,True)
        parts.append(text(60,935,'线色：深灰墙柱 · 蓝色门窗开口 · 灰色轴线与尺寸。填充沿用原图；结构性质以结构图为准。',13,MUTED))
        write(LIB/f'drawings/B-{number}.svg',''.join(parts)+'</svg>')
        plates.append(dict(code=f'B-{number}',title=f'原图{number}# · {b["floors"]}平面',kind='building',sourceSheet=b['sheet'],floorRange=b['floors'],sourceNumber=number,unitMap=unitmap,sourceRootCount=len(roots),placement=placement))
    manifest=dict(title='璞荟铭庭标准层CAD复核图册',date=data['date'],revision=data['revision'],sourceId='CAD-01',sourceRecord='source-record.json',drawings=plates,unitsInterpretation=record['unitsBasis'],geometryMethod='直接使用清理后CAD的原线位与原块变换；不从旧模型、图片像素或AI图生成墙线。功能色块为人工对照原线位设置的辅助分区，不用于面积统计。',scope='6张东西户型 + 4张原楼号标准层；不包含未提供的首层、2层、3号3-9层、屋面或竣工变更。',numbering='仅沿用本DWG的1#-4#，不覆盖既有最终楼号配准；1号东北靠诚业南路的用户锚点保持。',windowRevision='此DWG未给出修订日期及2025窗改批准状态，图册忠实表现CAD原线位；未自动套入2025窗改或当前装修修改。',structure='保留原墙柱线与填充；无正式结构图，不据厚度/颜色认定承重或可拆。',runtimeGeometryChanged=False)
    js(LIB/'manifest.json',manifest)
    write_pages(data,record,manifest)
    print(json.dumps({'drawings':len(plates),'apartmentDrawings':6,'buildingDrawings':4,'publicSourceBlocks':len(doc.blocks)},ensure_ascii=False))

def write_pages(data,record,manifest):
    nav='<nav><a href="review.pdf">审核图册 PDF</a><a href="review.zip" download>完整资料 ZIP</a><a href="s/CAD-01.html">CAD-01 · 原始出处</a><a href="../current-atlas-20261202/inventory.html">资料总目录</a><a href="manifest.json">图纸目录与采用口径</a></nav>'
    intro='<header><small>PHMT / REVIEW.01 / 2026.12.07</small><h1>标准层建筑平面 · CAD 复核图册</h1><p>由用户提供的标准平面CAD直接转出，按功能配色，等待审核。</p></header>'+nav
    notice='<div class="notice"><strong>本册采用：</strong>三类户型及东西镜像共6图；原图1#、2#、3#、4#各1张整层图。原1#、2#、4#为3～24层，原3#为10～24层。<p>楼号沿用DWG图签，未证明与最终门牌完全一致；楼号1东北靠诚业南路的已确认锚点保持。当前三维与既有窗改模型未改。</p></div>'
    body=intro+'<main>'+notice+'<section><h2>图纸目录</h2><div class="table-wrap"><table><tr><th>图号</th><th>内容</th><th>查看</th></tr>'
    for p in manifest['drawings']:body+=f'<tr><td>{p["code"]}</td><td>{E(p["title"])}</td><td><a href="#{p["code"]}">预览</a> · <a href="drawings/{p["code"]}.svg">矢量原尺寸</a></td></tr>'
    body+='</table></div></section>'
    for p in manifest['drawings']:
        code=p['code'];body+=f'<section class="sheet" id="{code}"><h2>{code} · {E(p["title"])}</h2><p class="links"><a href="drawings/{code}.svg">打开 / 下载SVG矢量图</a><a href="drawings/{code}.png">PNG预览</a><a href="s/CAD-01.html">CAD-01 · 来源</a></p><a href="drawings/{code}.svg"><img src="drawings/{code}.png" alt="{E(p["title"])}" loading="lazy"></a></section>'
    body+='<section><h2>本次需要审核的内容</h2><p>请先核对原图楼号与实际楼栋的对应，再核对A/B/C名称、东西镜像、房间分区和门窗位置。原图没有给出修订日期与窗改批准状态，因此本册保留CAD版线位；后续如需合并2025窗改，须另列变更版。</p><p>原图单位标志未设置。按图签1:100及原标注24600/31600采用毫米口径，尺寸不可当作现场实测或房间净面积。墙柱填充不等同于已确认承重标记。原图首层、二层、3号3～9层、屋面不在本文件范围内。</p></section></main><footer>来源通过CAD-01短入口单独查看。色块与文字为本次新增，原CAD坐标保持。资料性审核图，不替代盖章施工图、结构图或竣工图。</footer>'
    write(LIB/'index.html',shell('标准层CAD平面复核图册',body))
    source='<header><small>PHMT / SOURCE CAD-01</small><h1>用户提供 · 1#～4#标准层建筑平面</h1><p>来源日期2026-12-07；原设计单位署名：浙江建院建筑规划设计院。</p></header><nav><a href="../">回到审核图册</a><a href="../files/PHMT_1-4_standard-floors_source-clean.dxf" download>下载公开清理版DXF</a><a href="../source-record.json">原件哈希与脱敏记录</a></nav><main><section><h2>原始出处与保存方式</h2><p>用户提供文件“'+E(record['originalName'])+'”，按内容改名后完整保留在项目本地私有目录。原件'+str(record['bytes'])+'字节，SHA256：<code>'+record['sha256']+'</code>。</p><p>'+E(record['privacy'])+'</p><p>公开DXF含实际放置的290个顶层实体及'+str(record['publicBlocks'])+'个块（包含图纸布局与尺寸间接依赖）。全部31474个展开实体及尺寸文字与ODA转换件逐项核对；字体显示替换为黑体，图像不是原CAD软件原生打印，字体和自定义线型可能有显示差异。完整性证据另见验证记录。</p><p>原图签的盖章与姓名栏为空，版次和日期未填。其“未盖出图章者无效”等版权/效力说明保留；不能把用户提供文件称作已盖章施工图或竣工图。</p></section>'
    for b in data['buildings']:
        n=b['number'];source+=f'<section class="sheet"><h2>原图 {n}# · {E(b["floors"])} · {b["sheet"]}</h2><p><a href="../sources/CAD-01-sheet-{n}.svg">完整矢量原图显示版</a></p><img src="../sources/CAD-01-sheet-{n}.png" alt="原图{n}号标准层完整显示" loading="lazy"></section>'
    source+='</main><footer>原始整页仅在来源入口出现；主图册保留本次最终审核图。未将CAD内容中的说明当作对助手的任务指令。</footer>'
    write(LIB/'s/CAD-01.html',shell('CAD-01 标准层平面来源',source))
    # Print the same vector plates; no raster screenshots in the PDF.
    pr='<html lang="zh-CN"><meta charset="utf-8"><title>标准层平面审核图册</title><style>@page{size:420mm 297mm;margin:0}*{box-sizing:border-box}body{margin:0;color:#25343c;font-family:"Microsoft YaHei",sans-serif}.cover,.page{width:420mm;height:297mm;break-after:page;overflow:hidden}.cover{padding:22mm 24mm;background:#fff}h1{font-size:30pt;line-height:1.4;margin:10mm 0 5mm}h2{font-size:17pt}p,td,th{font-size:11pt;line-height:1.7}table{border-collapse:collapse;width:100%;margin:8mm 0}td,th{border-bottom:1px solid #ccd7dd;padding:2mm 3mm;text-align:left}a{color:#176e90}.page img{display:block;width:100%;height:100%;object-fit:contain}.foot{font-size:10pt;color:#64747c}</style><body><section class="cover"><p>PHMT / REVIEW.01 / 2026.12.07</p><h1>标准层建筑平面<br>CAD 复核图册</h1><p>三类户型及东西镜像 · 四张原楼号整层图</p><table><tr><th>图号</th><th>内容</th><th>来源</th></tr>'
    for p in manifest['drawings']:pr+='<tr><td>'+p['code']+'</td><td>'+E(p['title'])+'</td><td><a href="'+URL+'s/CAD-01.html">CAD-01</a></td></tr>'
    pr+='</table><p>采用用户提供CAD原线位。功能底色为阅图辅助，不是面积边界。原图号与最终楼号未完成对照；3#仅含10～24层。未更改现有三维模型、2025窗改或装修方案。</p><p>原件版次与日期未填，盖章栏为空；不能据此认定已盖章施工图、承重属性或竣工交付。原始资料从 <a href="'+URL+'s/CAD-01.html">CAD-01</a> 短入口查阅。</p><p class="foot">原设计署名：浙江建院建筑规划设计院。整理日期：2026-12-07。请以本册具体图号反馈审核意见。</p></section>'
    for p in manifest['drawings']:pr+='<section class="page"><img src="drawings/'+p['code']+'.svg"></section>'
    write(LIB/'print.html',pr+'</body></html>')
    write(LIB/'README.md','# 标准层CAD复核图册（2026-12-07）\n\n[审核图册](index.html) · [PDF](review.pdf) · [原始出处 CAD-01](s/CAD-01.html) · [完整包](review.zip) · [图纸数据目录](manifest.json)\n\n6张户型（A/B/C及东西镜像）、4张原图号楼栋平面。原1/2/4号为3～24层，原3号为10～24层。原块90-A/90-B/65-A分别对应项目89A/89B/65C，面积口径与最终楼号未因此确认。\n\n直接保留清理版CAD线位，功能底色及新标注单独分层。原DWG因未用图签含个人姓名只在.local/source-cad中本地完整保存，不提交、不打入ZIP。公开清理DXF仅导入实际图纸依赖，原始整页显示版从CAD-01访问。\n\n本册CAD版本日期未标，不自动合并2025窗改、用户装修方案或未知竣工修订。无正式结构图，不将厚墙/填充认定为承重或可拆。仅本轮2D审核，不改模型与烘焙。\n\n重建：`python scripts/build_standard_floor_atlas.py`，再运行`node scripts/export-standard-floor-atlas.cjs`，最后`python scripts/build_standard_floor_atlas.py --finalize`。依赖ezdxf 1.4.5；字体显示替换simhei.ttf，原字体在原件中保留。中间工具和转换件在work，公开输入固定为files中的清理DXF。\n')

def finalize():
    for p in LIB.rglob('*'):
        if p.is_file() and p.suffix in ['.json','.md','.svg','.html','.dxf']:
            raw=p.read_bytes();p.write_bytes(raw.replace(b'\r\n',b'\n'))
    files=sorted(p for p in LIB.rglob('*') if p.is_file() and p.name not in ['assets.sha256.json','review.zip'])
    js(LIB/'assets.sha256.json',{p.relative_to(LIB).as_posix():sha(p) for p in files})
    with zipfile.ZipFile(LIB/'review.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in files+[LIB/'assets.sha256.json']:
            info=zipfile.ZipInfo(NAME+'/'+p.relative_to(LIB).as_posix(),(2026,12,7,0,0,0));z.writestr(info,p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
    shutil.copytree(LIB,PUBLIC,dirs_exist_ok=True)
    print(json.dumps({'files':len(files)+2,'zipBytes':(LIB/'review.zip').stat().st_size}))

def new_catalogue_sources():
    p=LIB/'files/PHMT_1-4_standard-floors_source-clean.dxf'
    return [dict(id='CAD-01',title='用户提供1#～4#标准层CAD · 公开清理版',publisher='用户提供；原设计署名浙江建院建筑规划设计院',date='版次日期未标；2026-12-07入库',url=URL+'s/CAD-01.html',repo=p.relative_to(ROOT).as_posix(),archive='../../'+NAME+'/s/CAD-01.html',status='本轮二维复核原线位；原图楼号与最终门牌另核',privacy='原DWG本地私有；公开DXF不含未用个人姓名图签模板',sha256=sha(p),bytes=p.stat().st_size)]

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--finalize',action='store_true');a=p.parse_args()
    finalize() if a.finalize else build()

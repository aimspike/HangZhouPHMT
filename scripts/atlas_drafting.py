"""Source based architectural plates with separate drawing and annotation zones.

SVG is the editable master. Embedded W01 images retain the PDF image bytes;
they are final proposal extracts, never synthetic reconstructions of facades.
"""
from pathlib import Path
from html import escape
import base64,hashlib,json,math,sys

INK='#20282d';GREY='#6d777c';LIGHT='#d7dde0';BLUE='#276b86';AMBER='#9b681f';RED='#97464a'
SOURCE='references/phmt/window-change-2025/files/W01-facade-window-optimization-20250825.pdf'

def digest(b):return hashlib.sha256(b).hexdigest()
def segment(w,a,b):
    dx=w['b'][0]-w['a'][0];dz=w['b'][1]-w['a'][1];length=math.hypot(dx,dz)
    return [(w['a'][0]+dx/length*v,w['a'][1]+dz/length*v) for v in [a,b]]

class Plate:
    def __init__(self,title,code,subtitle,url,side=True):
        self.title=title;self.code=code;self.url=url;self.protected=[];self.side=side;self.hatch_index=0
        self.parts=['<svg xmlns="http://www.w3.org/2000/svg" xmlns:inkscape="http://www.inkscape.org/namespaces/inkscape" width="1600" height="1100" viewBox="0 0 1600 1100" role="img">',f'<title>{escape(title)}</title>',
          '<style>text{font-family:"Microsoft YaHei","PingFang SC",sans-serif}path,line,rect,polygon{stroke-linejoin:miter;stroke-linecap:butt}</style>',
          '<defs><pattern id="structure-hatch" width="7" height="7" patternUnits="userSpaceOnUse"><path d="M-2,2L2,-2M0,7L7,0M5,9L9,5" stroke="#97464a" stroke-width=".9"/></pattern><pattern id="site-hatch" width="9" height="9" patternUnits="userSpaceOnUse"><path d="M0,9L9,0" stroke="#c4cdd0" stroke-width=".65"/></pattern></defs>',
          '<rect width="1600" height="1100" fill="white"/>']
        self.rect(24,24,1552,1052,'none',INK,1.7)
        self.text(52,53,'PHMT  /  建筑资料整理',15,GREY,role='title')
        self.text(52,95,title,29,INK,weight=600,role='title');self.text(1546,62,code,25,INK,anchor='end',weight=600,role='title')
        self.text(1546,94,'REV.02  ·  2026.12.02',13,GREY,anchor='end',role='title')
        self.line((24,116),(1576,116),INK,1.2);self.text(52,146,subtitle,15,GREY,role='subtitle')
        if side:self.line((1190,170),(1190,934),LIGHT,.9)
        self.line((24,960),(1576,960),INK,1.2);self.line((24,1021),(1576,1021),LIGHT,.8)
        for x in [1060,1350]:self.line((x,960),(x,1076),INK,.8)
        self.text(52,987,'项目  杭州 · 璞荟铭庭',15,role='titleblock')
        self.text(52,1009,'资料整理图；未标构造、净尺寸及结构属性待正式资料核实。',13,GREY,role='titleblock')
        self.text(1080,985,'图纸类型',12,GREY,role='titleblock');self.text(1080,1010,'资料复核 / 非施工图',16,role='titleblock')
        self.text(1370,985,'图号 / 修订',12,GREY,role='titleblock');self.text(1370,1010,code+' / 02',19,weight=600,role='titleblock')
        self.text(1080,1043,'尺寸按标注读取',13,GREY,role='titleblock');self.text(1080,1066,'页面缩放后不得量图',13,GREY,role='titleblock')
        self.text(1370,1043,'复核日期',12,GREY,role='titleblock');self.text(1370,1066,'2026-12-02',16,role='titleblock')
    def group(self,name):self.parts.append(f'<g id="{name}" data-layer="{name}" inkscape:groupmode="layer" inkscape:label="{name}">')
    def close(self):self.parts.append('</g>')
    def line(self,a,b,color=INK,width=1,dash=None,extra='',protect=False):
        self.parts.append(f'<path d="M{a[0]:.3f},{a[1]:.3f} L{b[0]:.3f},{b[1]:.3f}" fill="none" stroke="{color}" stroke-width="{width}"'+(f' stroke-dasharray="{dash}"' if dash else '')+(' data-protected-content="true"' if protect else '')+' '+extra+'/>')
        if protect:self.protected.append((min(a[0],b[0])-width/2,min(a[1],b[1])-width/2,max(a[0],b[0])+width/2,max(a[1],b[1])+width/2))
    def rect(self,x,y,w,h,fill='none',stroke=INK,width=1,extra='',protect=False):
        hatch=fill if fill.startswith('url(') else None
        if hatch:fill='none'
        self.parts.append(f'<rect x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="{h:.3f}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" '+('data-protected-content="true" ' if protect else '')+extra+'/>')
        if hatch:self.hatch([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],RED if 'structure' in hatch else '#c4cdd0')
        if protect:self.protected.append((x,y,x+w,y+h))
    def poly(self,pts,fill='none',stroke=INK,width=1,dash=None,extra=''):
        hatch=fill if fill.startswith('url(') else None
        if hatch:fill='none'
        self.parts.append('<polygon points="'+' '.join(f'{x:.3f},{y:.3f}' for x,y in pts)+f'" fill="{fill}" stroke="{stroke}" stroke-width="{width}"'+(f' stroke-dasharray="{dash}"' if dash else '')+' '+extra+'/>')
        if hatch:self.hatch(pts,RED if 'structure' in hatch else '#c4cdd0')
    def hatch(self,pts,color):
        self.hatch_index+=1;id='hatch-clip-'+str(self.hatch_index);points=' '.join(f'{x:.3f},{y:.3f}' for x,y in pts)
        self.parts.append(f'<defs><clipPath id="{id}"><polygon points="{points}"/></clipPath></defs>')
        x0=min(p[0] for p in pts);y0=min(p[1] for p in pts);w=max(p[0] for p in pts)-x0;h=max(p[1] for p in pts)-y0
        commands=' '.join(f'M{x0+t:.3f},{y0+h:.3f}l{h:.3f},-{h:.3f}' for t in range(-math.ceil(h),math.ceil(w)+1,7))
        self.parts.append(f'<path d="{commands}" fill="none" stroke="{color}" stroke-width=".7" clip-path="url(#{id})"/>')
    def text(self,x,y,value,size=17,color=INK,anchor='start',weight=400,role='annotation',extra=''):
        for i,line in enumerate(str(value).split('\n')):
            self.parts.append(f'<text x="{x:.3f}" y="{y+i*size*1.45:.3f}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}" data-text-role="{role}" {extra}>{escape(line)}</text>')
    def wrap(self,x,y,text,width=325,size=17,color=INK,role='annotation'):
        line='';used=0
        for ch in text:
            w=size*(.57 if ord(ch)<128 else 1)
            if ch=='\n' or (used+w>width and ch not in '。，；：、！？）》】%㎡'):
                self.text(x,y,line,size,color,role=role);y+=size*1.6;line='';used=0
                if ch=='\n':continue
            line+=ch;used+=w
        if line:self.text(x,y,line,size,color,role=role);y+=size*1.6
        return y
    def notes(self,sections):
        self.group('notes');y=195
        for title,lines in sections:
            self.text(1220,y,title,20,INK,weight=600);self.line((1220,y+14),(1544,y+14),LIGHT,.8);y+=47
            for line in lines:y=self.wrap(1220,y,line)+15
            y+=15
        assert y<945,(self.code,'notes overflow',y)
        self.close()
    def sources(self,sources):
        self.text(52,1043,'来源',12,GREY,role='titleblock');x=100
        for id,page in sources:
            name=id+(f' · p{page}' if page else '')
            self.parts.append(f'<a href="{self.url}s/{id}.html'+(f'?p={page}' if page else '')+'">');self.text(x,1043,name,14,BLUE,role='source');self.parts.append('</a>');x+=len(name)*8.2+22
        self.text(52,1067,'可编辑SVG排版与线稿；图像原件通过来源短链接查阅。',13,GREY,role='titleblock')
    def caption(self,x,y,title,sub=None):
        self.text(x,y,title,20,weight=600,role='caption')
        if sub:self.text(x,y+28,sub,14,GREY,role='caption')
    def image(self,asset,box,mirror=False):
        x,y,w,h=box;iw,ih=asset['width'],asset['height'];s=min(w/iw,h/ih);ww,hh=iw*s,ih*s;xx=x+(w-ww)/2;yy=y+(h-hh)/2
        if mirror:self.parts.append(f'<g transform="translate({2*xx+ww},0) scale(-1,1)">')
        self.parts.append(f'<image x="{xx:.3f}" y="{yy:.3f}" width="{ww:.3f}" height="{hh:.3f}" href="data:image/jpeg;base64,{asset["base64"]}" data-source-image="{asset["name"]}" data-source-page="{asset["page"]}" data-source-xref="{asset["xref"]}" data-image-mirrored="{str(mirror).lower()}" data-protected-content="true"/>')
        if mirror:self.parts.append('</g>')
        return xx,yy,ww,hh
    def end(self):return ''.join(self.parts)+'</svg>'

class Drafting:
    def __init__(self,root,lib,site,url):self.root=root;self.lib=lib;self.site=site;self.url=url;self.art={};self.records=[]
    def prepare(self):
        try:import pymupdf as fitz
        except ImportError:
            sys.path.insert(0,'C:/PHMT/work/privacy-runtime');import pymupdf as fitz
        doc=fitz.open(self.root/SOURCE)
        # Select visible final-proposal images by their page placement. p15 has
        # a covered image (76); xref78 is the visible topmost final entrance.
        selected={'tower-1':(2,26),'tower-2':(3,33),'tower-3':(4,36),'tower-4':(5,39),
          'material-wall':(6,42),'material-crown':(7,50),'window-A':(8,54),'window-B':(9,58),'window-C':(10,62),
          'entry-1':(12,68),'entry-2':(13,71),'entry-3':(14,73),'entry-4':(15,78)}
        folder=self.lib/'art';folder.mkdir(exist_ok=True)
        for name,(page,xref) in selected.items():
            item=doc.extract_image(xref);raw=item['image'];assert item['ext']=='jpeg'
            p=folder/(name+'.jpg');p.write_bytes(raw)
            asset=dict(name=name,page=page,xref=xref,width=item['width'],height=item['height'],sha256=digest(raw),bytes=len(raw),path='art/'+p.name,source=SOURCE,sourceSha256=digest((self.root/SOURCE).read_bytes()),method='PDF embedded image extraction; original JPEG bytes, no recolour, inpaint or geometric invention',pageRects=[list(r) for r in doc[page-1].get_image_rects(xref)])
            self.records.append(asset);self.art[name]={**asset,'base64':base64.b64encode(raw).decode()}
        (self.lib/'drawing-provenance.json').write_text(json.dumps({'revision':2,'date':'2026-12-02','assets':self.records,'note':'Only final-proposal image objects are used. Original pages and before schemes stay behind short source links. p15 xref76 is hidden by xref78 and deliberately excluded.'},ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    def plate(self,title,code,sub,side=True):return Plate(title,code,sub,self.url,side)
    def transform(self,p,mirror=False):
        c=p['config'];s=min(820/c['width'],610/c['depth']);left=600-c['width']*s/2;top=540-c['depth']*s/2;ox,oz=c['offset']
        def pt(x,z):return left+((c['width']-(x-ox)) if mirror else x-ox)*s,top+(z-oz)*s
        return pt,s,left,top
    def draw_plan(self,p,mirror=False):
        id=p['id'];d=self.plate(p['title']+' · 建筑平面'+(' / 镜像' if mirror else ''),id+('-E' if mirror else '-W'),'尺寸单位 mm  /  原图尺寸链 + 当前项目墙线  /  阳台、设备平台不增设封窗')
        pt,s,left,top=self.transform(p,mirror);c=p['config'];ox,oz=c['offset'];ww,hh=c['width'],c['depth']
        d.group('floor');d.poly([pt(*q) for q in c['slab']],'#fcfcfa','none')
        for r in c['rooms']:
            if 'equipment' in r['id'] or r['id']=='balcony':
                a=pt(r['x'],r['z']);b=pt(r['x']+r['w'],r['z']+r['d']);d.rect(min(a[0],b[0]),a[1],abs(b[0]-a[0]),b[1]-a[1],'#f1f3f3','none')
        d.close();d.group('walls')
        for w in p['layout']['walls']:
            length=math.dist(w['a'],w['b']);cursor=0
            for o in sorted(w.get('openings',[]),key=lambda o:o['a'])+[{'a':length,'b':length}]:
                if o['a']>cursor:
                    a,b=map(lambda q:pt(*q),segment(w,cursor,o['a']))
                    d.line(a,b,GREY if w.get('guard') else INK,max(1.2,w['t']*s),'5 4' if w.get('guard') else None,extra=f'data-wall="{w["id"]}"',protect=True)
                cursor=o['b']
        d.close();d.group('windows')
        for w in p['layout']['walls']:
            for o in w.get('openings',[]):
                if o['kind'] not in ['window','sliding']:continue
                a,b=map(lambda q:pt(*q),segment(w,o['a'],o['b']));dx,dy=b[0]-a[0],b[1]-a[1];length=math.hypot(dx,dy);nx,ny=-dy/length,dx/length;color=AMBER if o.get('scheme') else BLUE
                for off in [-w['t']*s/2,0,w['t']*s/2]:d.line((a[0]+nx*off,a[1]+ny*off),(b[0]+nx*off,b[1]+ny*off),color,1.1,extra=f'data-opening="{o.get("sourceId",o.get("id",w["id"]))}"',protect=True)
                for q in [a,b]:d.line((q[0]+nx*w['t']*s/2,q[1]+ny*w['t']*s/2),(q[0]-nx*w['t']*s/2,q[1]-ny*w['t']*s/2),INK,1,protect=True)
                if o.get('lining'):d.line((a[0]+nx*8,a[1]+ny*8),(b[0]+nx*8,b[1]+ny*8),AMBER,2,'5 3',extra='data-lining-mm="900"',protect=True)
        d.close();d.group('doors')
        for door in p['layout']['doors']:
            horizontal=door['axis']=='x';a=(door['start'],door['fixed']) if horizontal else (door['fixed'],door['start']);b=(door['end'],door['fixed']) if horizontal else (door['fixed'],door['end'])
            aa,bb=pt(*a),pt(*b);d.line(aa,bb,GREY,.7,'4 3',extra=f'data-current-door="{door["id"]}"')
            # Display an opening/leaf symbol without promoting model swing to
            # developer delivery evidence. Current hinge/angle remains keyed.
            hinge=a if door['hingeSide']=='left' else b;free=b if door['hingeSide']=='left' else a
            vec=(free[0]-hinge[0],free[1]-hinge[1]);angle=door['angle'];co,si=math.cos(angle),math.sin(angle)
            leaf=(hinge[0]+vec[0]*co+vec[1]*si,hinge[1]-vec[0]*si+vec[1]*co);ha,lf=pt(*hinge),pt(*leaf)
            d.line(ha,lf,GREY,1.1,protect=True)
            sweep=[pt(hinge[0]+vec[0]*math.cos(angle*t/20)+vec[1]*math.sin(angle*t/20),hinge[1]-vec[0]*math.sin(angle*t/20)+vec[1]*math.cos(angle*t/20)) for t in range(21)]
            if abs(angle)<math.pi*.75:
                for v,q in zip(sweep,sweep[1:]):d.line(v,q,LIGHT,.7)
        d.close();d.group('source-black')
        for i,b in enumerate(p['layout']['bearing']):
            a,q=pt(*b['a']),pt(*b['b']);horizontal=abs(a[1]-q[1])<.001;t=b['t']*s
            x,y,w,h=(min(a[0],q[0]),a[1]-t/2,abs(q[0]-a[0]),t) if horizontal else (a[0]-t/2,min(a[1],q[1]),t,abs(q[1]-a[1]))
            d.rect(x,y,w,h,'url(#structure-hatch)',RED,.7,extra=f'data-source-black="{id}-S{i+1:02}" data-confirmed-bearing="false"',protect=True)
        d.close();d.group('room-labels')
        for r in c['rooms']:
            name=r['name'];small='equipment' in r['id'] or r['id']=='storage';size=14 if small else 18
            if 'equipment' in r['id']:name='北平台' if r['id']=='equipment2' else '南平台'
            x,y=pt(r['x']+r['w']/2,r['z']+r['d']/2)
            # Place labels only in free pockets, avoiding wall and leaf bboxes.
            candidates=[(x,y+5)]+[(x+dx*s,y+dy*s+5) for dx,dy in [(0,.22),(0,-.25),(.18,0),(-.18,0),(0,.45),(0,-.45),(.3,.25),(-.3,.25)]]
            width=len(name)*size
            def clear(q):
                box=(q[0]-width/2-3,q[1]-size-3,q[0]+width/2+3,q[1]+4)
                return all(box[2]<v[0] or box[0]>v[2] or box[3]<v[1] or box[1]>v[3] for v in d.protected)
            chosen=next((q for q in candidates if clear(q)),None)
            if chosen is None:
                size=12;width=len(name)*size;chosen=next((q for q in candidates if clear(q)),(x,y+5))
            d.text(*chosen,name,size,INK,anchor='middle',role='room-label',extra=f'data-room="{r["id"]}"')
        d.close();d.group('dimensions')
        for side,values in p['dims'].items():
            pos=0;horizontal=side in ['north','south'];sign=(-1 if side in ['north','west'] else 1)
            if not horizontal and mirror:sign*=-1
            for value in values:
                a=pt(ox+pos/1000 if horizontal else ox+(0 if side=='west' else ww),oz+(0 if side=='north' else hh) if horizontal else oz+pos/1000)
                b=pt(ox+(pos+value)/1000 if horizontal else ox+(0 if side=='west' else ww),oz+(0 if side=='north' else hh) if horizontal else oz+(pos+value)/1000)
                if horizontal:
                    y=(top if side=='north' else top+hh*s)+sign*37;aa=(a[0],y);bb=(b[0],y)
                    tiny=abs(b[0]-a[0])<35;ty=y-9-(20 if tiny else 0);d.text((a[0]+b[0])/2,ty,str(value),14,GREY,anchor='middle',role='dimension')
                else:
                    x=(min(pt(ox,oz)[0],pt(ox+ww,oz)[0]) if sign<0 else max(pt(ox,oz)[0],pt(ox+ww,oz)[0]))+sign*39;aa=(x,a[1]);bb=(x,b[1]);d.text(x+sign*10,(a[1]+b[1])/2+5,str(value),14,GREY,anchor='end' if sign<0 else 'start',role='dimension')
                d.line(aa,bb,GREY,.65)
                for src,end in [(a,aa),(b,bb)]:d.line(src,end,LIGHT,.6);d.line((end[0]-3,end[1]+4),(end[0]+3,end[1]-4),INK,1)
                pos+=value
        d.close()
        d.notes([('图纸依据',[f'W01 第{p["page"]}页核对房间、外侧尺寸链及改窗部位。','建筑墙线采用当前项目数据；未标线位为近似。']),('当前采用',['89A客厅去窗下墙、内衬墙。' if id=='A' else '主卧外窗扩至落地；内侧保留900mm高内衬墙。','生活阳台与设备平台保持开放。']),('制图图例',['深灰：墙体及洞口。','蓝色：既有窗；赭色：变更窗。','斜线：原图实黑区域，承重待结构图。','细灰门扇：当前模型开启示意，非供货认定。'])])
        d.text(85,925,'原图尺寸链按标注转录；单位 mm。图面不提供室内净尺寸或墙体拆改许可。',14,GREY,role='annotation')
        d.sources([('W01',p['page']),('M-'+id,None)]);return d.end()
    def site_drawing(self,kind):
        titles={'S01':'小区总平面 · 楼号定位','S02':'小区总平面 · 交通与公共配套','S03':'住宅首层轮廓 · 分栋核对'}
        d=self.plate(titles[kind],kind,'G01图面正交整理  /  最终楼号另据NUM-01  /  1号东北用户确认，其余三栋配准暂定',side=kind!='S03')
        if kind=='S03':
            for i,b in enumerate(sorted(self.site['buildings'],key=lambda b:b['id'])):
                x=90+i%2*760;y=235+i//2*385;xs=[p[0] for p in b['poly']];ys=[p[1] for p in b['poly']];scale=1.8
                d.caption(x,y-30,b['id']+'号楼','东北用户确认' if b['id']=='1' else '地理对应配准暂定')
                d.group('building-'+b['id']);d.poly([(x+100+(a-min(xs))*scale,y+45+(q-min(ys))*scale) for a,q in b['poly']],'url(#site-hatch)',INK,2,extra=f'data-building="{b["id"]}" data-protected-content="true"');d.close()
                d.text(x,y+310,'24层；轮廓据G01工程'+b['engineeringId']+'号。首层线位概化，不推定户号。',15,GREY,role='caption')
            d.sources([('G01',1),('BN01',None),('NUM-01',None)]);return d.end()
        scale=.84
        def pt(x,y):return 115+(x-730)*scale,192+(y-590)*scale
        d.group('site-boundary');d.poly([pt(*q) for q in self.site['boundary']],'#fafbf9',INK,1.6,extra='data-site-boundary="true"');d.close()
        loop=[(811,717),(1459,717),(1505,770),(1518,1350),(1460,1385),(837,1385),(801,1355),(800,790),(811,717)]
        d.group('site-roads')
        for a,b in zip(loop,loop[1:]):d.line(pt(*a),pt(*b),'#e8ecee',24);d.line(pt(*a),pt(*b),'#c4cdd0',.65,'7 5')
        d.close();d.group('site-fire')
        for i,box in enumerate(self.site['fireAreas']):
            x,y,w,h=box;a=pt(x,y);d.rect(*a,w*scale,h*scale,'none',BLUE,1,'stroke-dasharray="6 4"');d.text(a[0]+w*scale/2,a[1]+h*scale/2+5,'登高场地',13,BLUE,anchor='middle',role='site-label')
        d.close();d.group('site-buildings')
        for b in self.site['buildings']:
            poly=[pt(*q) for q in b['poly']];d.poly(poly,'url(#site-hatch)',INK,1.8,extra=f'data-building="{b["id"]}"');xs=[q[0] for q in poly];ys=[q[1] for q in poly];x=(min(xs)+max(xs))/2;y=(min(ys)+max(ys))/2
            d.rect(x-40,y-23,80,46,'white','none');d.text(x,y-2,b['id']+'号楼',23,weight=600,anchor='middle',role='site-label');d.text(x,y+19,'24层',13,GREY,anchor='middle',role='site-label')
        d.close();d.group('site-facilities')
        for f in self.site['facilities']:
            x,y,w,h=f['box'];a=pt(x,y);d.rect(*a,w*scale,h*scale,'#eff2ec',GREY,.8);d.text(a[0]+w*scale/2,a[1]+h*scale/2+5,f['id'],14,INK,anchor='middle',role='site-label')
        for e in self.site['entries']:
            a=pt(*e['point']);d.poly([(a[0],a[1]-8),(a[0]-7,a[1]+7),(a[0]+7,a[1]+7)],AMBER,'none')
            d.text(a[0],a[1]+25,e['id'],13,AMBER,anchor='middle',role='site-label')
        d.close()
        # Road labels occupy the outer margin, never the plot or source image.
        d.text(485,181,'北侧道路',19,GREY,anchor='middle',role='road-label');d.text(485,920,'创智街',21,INK,anchor='middle',role='road-label')
        d.text(870,560,'诚\n业\n南\n路',20,INK,anchor='middle',role='road-label');d.text(85,550,'西\n侧\n公\n租\n房',17,GREY,anchor='middle',role='road-label')
        d.text(1040,234,'N',20,INK,anchor='middle',role='annotation');d.line((1016,306),(1039,250),INK,1.7);d.poly([(1039,250),(1027,262),(1042,269)],INK,'none');d.text(977,340,'据G01指北',13,GREY)
        if kind=='S01':sections=[('当前楼号',['北排：西2号、东1号。','南排：西3号、东4号。','1号东北由用户确认；其余图面配准暂定。']),('配套索引',['F01/F02  公共配电用房','F03  物业 / 社区配套','F04  集中绿地 601㎡','F05  体育场地 225㎡','F06/F07  儿童100㎡ / 幼儿60㎡']),('精度与用途',['几何及24层据G01，编号另据NUM-01。','图面为概化，不作测绘或消防设计依据。'])]
        else:sections=[('公共配套',[f['id']+'  '+f['name'].replace('\n',' ') for f in self.site['facilities']]),('出入口',[e['id']+'  '+e['name'] for e in self.site['entries']]),('图例',['蓝色虚框：消防登高场地。','灰色通带：交通联系示意。'])]
        d.notes(sections);d.sources([('G01',1),('BN01',None),('NUM-01',None)]);return d.end()
    def unit_elevations(self,p):
        d=self.plate(p['title']+' · 四向开口定位',p['id']+'-ELEV','按当前平面展开退台外墙  /  窗宽位置来自平面  /  未标窗高、窗台及分格不作设计推定',side=False)
        c=p['config'];ox,oz=c['offset'];ww,hh=c['width'],c['depth'];review=json.loads((self.root/'references/phmt/plan-review-20261201/review-data.json').read_text(encoding='utf8'))
        for i,side in enumerate(['north','south','west','east']):
            bx=80+i%2*770;by=220+i//2*350;width=660;ground=by+220;span=ww if side in ['north','south'] else hh
            d.caption(bx,by-30,{'north':'北向','south':'南向','west':'西向','east':'东向'}[side]+'开口定位')
            d.line((bx,ground),(bx+width,ground),INK,1.4);d.line((bx,by+20),(bx+width,by+20),LIGHT,.7,'6 4')
            for w in p['layout']['walls']:
                hor=w['a'][1]==w['b'][1]
                for o in w.get('openings',[]):
                    if o['kind']!='window':continue
                    a,b=segment(w,o['a'],o['b']);mid=((a[0]+b[0])/2,(a[1]+b[1])/2)
                    if p['id']=='A':target='north' if hor and mid[1]<3 else 'south' if hor else 'west'
                    else:target=next(q['side'] for q in review['plans']['ABC'.index(p['id'])]['windows'] if q['id']==o['sourceId'])
                    if side!=target:continue
                    lo,hi=sorted([a[0]-ox,b[0]-ox] if hor else [a[1]-oz,b[1]-oz])
                    if side in ['north','east']:lo,hi=span-hi,span-lo
                    x=bx+lo/span*width;cw=(hi-lo)/span*width;changed=bool(o.get('scheme'));top=by+45;bottom=ground if changed else ground-36
                    d.rect(x,top,cw,bottom-top,'#f0f4f6',AMBER if changed else BLUE,1.4,extra=f'data-window-elevation="{o.get("sourceId",o.get("id",w["id"]))}"',protect=True)
                    if changed:
                        for v in o.get('mullions',[0,1])[1:-1]:d.line((x+cw*v,top),(x+cw*v,bottom),BLUE,1)
                        for t in o.get('transoms',[]):d.line((x+cw*t['from'],bottom-175*t['height']/2.2),(x+cw*t['to'],bottom-175*t['height']/2.2),BLUE,1)
                        if o.get('lining'):d.rect(x,bottom-72,cw,72,'url(#structure-hatch)',AMBER,.6,extra='data-lining-mm="900"')
                    else:
                        d.line((x+5,top+12),(x+cw-5,bottom-12),LIGHT,.7)
            entry=next(q for q in p['layout']['doors'] if q.get('entry'));entry_side='east' if p['id']=='A' else 'north'
            if side==entry_side:
                hor=entry['axis']=='x';span2=ww if hor else hh;origin=ox if hor else oz;lo,hi=entry['start']-origin,entry['end']-origin
                if side in ['north','east']:lo,hi=span2-hi,span2-lo
                x=bx+lo/span2*width;w=(hi-lo)/span2*width;d.rect(x,by+55,w,165,'none',INK,1.3,extra='data-entry-elevation="true"',protect=True)
            d.text(bx,ground+32,'普通窗仅标定位；竖向用图示符号，非窗表尺寸。',14,GREY,role='caption')
        d.text(80,932,'变更窗竖向表达见 W-CURRENT；开口位置与对应平面共用数据。全部平台和生活阳台不追加封窗。',16,GREY)
        d.sources([('W01',p['page']),('M-'+p['id'],None)]);return d.end()
    def window_details(self,plans):
        d=self.plate('三类户型 · 调整后窗立面与当前内侧','W-CURRENT','公示调整后立面按原附件图像提取  /  A当前去墙修订另列  /  所有文字置于图外',side=False)
        for i,p in enumerate(plans):
            bx=65+i*515;d.caption(bx,205,p['title'],'W01调整后图'+(' / 当前西边套镜像' if p['id']=='A' else ' / 原公示图向'))
            d.image(self.art['window-'+p['id']],(bx,260,460,325),mirror=p['id']=='A')
            d.text(bx,630,'当前项目采用',17,weight=600,role='caption')
            lines=['客厅侧窗：宽幅通高玻璃 + 窄列上下格。','A当前拆除窗下墙及内衬墙。','公示内衬墙要求通过来源链接保留。'] if p['id']=='A' else ['主卧南窗：扩展为落地外窗。','室内保留900mm高内衬墙。','平台和阳台不增设封窗。']
            yy=672
            for line in lines:yy=d.wrap(bx,yy,line,455,17,role='annotation')+14
            if p['id']!='A':d.rect(bx,840,42,20,'url(#structure-hatch)',AMBER,.7,extra='data-lining-mm="900"');d.text(bx+57,857,'900mm内衬墙（室内侧）',15,GREY)
        d.text(65,930,'上列为资料中可见的调整后立面形态；不从效果图反推未标净尺寸、开启扇、玻璃性能或节点。',16,GREY)
        d.sources([('W01',8),('W01',9),('W01',10),('M-A',None),('M-B',None),('M-C',None)]);return d.end()
    def tower_elevations(self,number):
        d=self.plate(number+'号楼 · 提升方案外观与入口',f'T{number}-E','沿用W01公示楼号  /  提取提升方案的可见建筑形态  /  不补绘无原件支持的四向施工立面')
        d.caption(80,210,'01  主楼外观','W01 第'+str(int(number)+1)+'页 · 提升方案')
        d.image(self.art['tower-'+number],(80,260,435,635))
        d.caption(565,210,'02  首层入口与雨棚','W01 第'+str(11+int(number))+'页 · 提升方案')
        d.image(self.art['entry-'+number],(565,260,570,385))
        d.text(565,710,'可见特征',18,weight=600)
        yy=751
        for line in ['主楼线条、窗墙分格及首层形态按原图保留。','公示注明：首层裙房未作变更，以原施工图为准。','入口图所示提升仅限单元入户雨棚。']:
            yy=d.wrap(565,yy,line,555,17)+18
        d.notes([('图像来源',['主楼采用W01第'+str(int(number)+1)+'页提升方案。','入口采用W01第'+str(11+int(number))+'页提升方案。','保留原图可见构件与建筑比例。']),('楼号与方位',['本页沿用W01的'+number+'号楼标识。','地理位置与工程编号对应见NUM-01；2/3/4仍配准暂定。']),('资料边界',['未取得完整北立面、四向正投影和施工门窗表。','本页为公示形态复核，不能作为施工图或交付规格证明。'])])
        d.sources([('W01',int(number)+1),('W01',11+int(number)),('NUM-01',None)]);return d.end()
    def shared_facade(self):
        d=self.plate('住宅外墙 · 共用材料与构件','E-COMMON','原附件细部图提取 + 图外索引  /  图内不覆盖文字或长引线')
        d.caption(70,205,'01  标准层外墙细部','W01 p6 · 保留原附件建筑图像')
        d.image(self.art['material-wall'],(70,255,1070,305))
        d.caption(70,635,'02  屋顶构架与上部细部','W01 p7 · 保留原附件建筑图像')
        d.image(self.art['material-crown'],(70,680,1070,245))
        d.notes([('公示材料名称',['米白色水包水涂料','浅灰色水包水涂料','中灰色铝型材线条','银灰色铝板','银灰色金属漆','浅灰色金属网']),('采用方式',['相同材料和构件合并登记；各栋入口单独列图。','色彩仅为效果图表达，不作为材料色卡。']),('构造待核',['厚度、连接、防水、防火及材料交付规格需正式节点和清单。'])])
        d.sources([('W01',6),('W01',7)]);return d.end()


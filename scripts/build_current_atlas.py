"""Current PHMT drawing atlas. The report contains final derivatives only.

Original material is reachable through short source identifiers, separately.
No viewer geometry, bake or private source is modified by this builder.
"""
from pathlib import Path
from html import escape as esc
import argparse,csv,hashlib,json,math,re,shutil,subprocess,zipfile
from pypdf import PdfReader,PdfWriter
from build_room_plans import Drawing

ROOT=Path(__file__).resolve().parents[1]
NAME='current-atlas-20261202'
LIB=ROOT/'references/phmt'/NAME
PUBLIC=ROOT/'docs/library'/NAME
URL='https://aimspike.github.io/HangZhouPHMT/preview/main/library/'+NAME+'/'
INK='#243c48';BLUE='#257d98';RED='#97434a';GREEN='#4c8270';GOLD='#ba822d';MUTED='#637d85'


def read(p):return json.loads((ROOT/p).read_text(encoding='utf-8'))
def write(p,s):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8',newline='\n')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def inventory_bytes(p):
    raw=p.read_bytes()
    return raw.replace(b'\r\n',b'\n') if p.suffix.lower() in ['.md','.json','.csv','.svg','.html','.txt'] else raw
def jsonwrite(p,d):write(p,json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def source_link(id,page=None):return f'<a href="s/{id}.html'+(f'?p={page}' if page else '')+f'">{id}'+(f' · p{page}' if page else '')+'</a>'


class Sheet(Drawing):
    def __init__(self,title,code,subtitle):
        self.parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1100" viewBox="0 0 1600 1100" role="img">',f'<title>{esc(title)}</title>',
          '<style>text{font-family:"Microsoft YaHei","PingFang SC",sans-serif;fill:#243c48}</style><rect width="1600" height="1100" fill="white"/>']
        self.rect(0,0,1600,113,'#edf2ef');self.text(35,30,'PHMT / CURRENT DRAWING ATLAS / 2026.12.02',15,MUTED)
        self.text(35,72,title,32,weight=700);self.text(35,100,subtitle,16);self.text(1560,32,code,18,anchor='end',weight=700)
        self.line((35,1015),(1565,1015),'#ccd9d7');self.text(35,1045,'当前整理图 · 墙线正交 · 未标净尺寸与构造近似 · 非测绘、结构鉴定或施工交付认定。',16,MUTED)
    def poly(self,pts,fill='none',stroke=INK,width=2,dash=None,extra=''):
        self.parts.append('<polygon points="'+' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)+f'" fill="{fill}" stroke="{stroke}" stroke-width="{width}"'+(f' stroke-dasharray="{dash}"' if dash else '')+' '+extra+'/>')
    def sources(self,items):
        x=35
        for id,page in items:
            label=id+(f'·p{page}' if page else '')
            self.parts.append(f'<a href="{URL}s/{id}.html'+(f'?p={page}' if page else '')+'" target="_blank">');self.text(x,1081,label,16,BLUE,weight=700);self.parts.append('</a>');x+=len(label)*10+35


def registry():
    sources=[]
    for item in read('references/phmt/drawings/manifest.json')['items']:
        id=item['id'];status='采用' if id in ['G01','G02','G03','H01','H02','H03'] else '参考归档'
        if id in ['E01','E03']:status='不作本项目建筑依据'
        sources.append({'id':id,'title':item['title'],'publisher':item.get('publisher','原目录记录'),'date':item.get('published','未标注'),'url':item.get('source_url',''),
            'repo':'references/phmt/drawings/'+item['file'],'archive':'../../phmt-drawings/'+item['file'],'status':status,'privacy':item.get('source_level','')})
        if id in ['G01','P03']:sources[-1]['status']='采用几何/层数；工程编号不作为最终楼号（NUM-01）'
        if id=='E02':sources[-1]['status']='采用销售楼号相邻关系；无指北针，方位依赖用户锚点（NUM-01）'
    review=read('references/phmt/building-number-20261202/review.json')
    for s in review['sources']:
        sources.append({'id':s['id'],'title':s['title'],'publisher':s['publisher'],'date':s['date'],'url':s['source_url'],
            'repo':'references/phmt/building-number-20261202/'+s['file'],'archive':'../../building-number-20261202/'+s['file'],'status':s['status'],'privacy':s['privacy']})
    sources.append({'id':'NUM-01','title':'楼号核对与原总平问题记录','publisher':'本项目核对记录（包含用户方位确认）','date':'2026-12-02',
        'url':'https://aimspike.github.io/HangZhouPHMT/preview/main/library/building-number-20261202/','repo':'references/phmt/building-number-20261202/review.json',
        'archive':'../../building-number-20261202/','status':'1号东北用户确认；2/3/4图面配准暂定，尚缺正式门牌对照','privacy':'不含私人合同或购房人身份信息'})
    for item in read('references/phmt/window-change-2025/manifest.json')['items']:
        for i,file in enumerate(item['files']):
            sources.append({'id':item['id']+('' if len(item['files'])==1 else '-'+str(i+1)),'title':item['title']+('' if len(item['files'])==1 else f'（{i+1}）'),'publisher':item.get('publisher','原目录记录'),
                'date':item.get('published','未标注'),'url':item.get('source_url',''),'repo':'references/phmt/window-change-2025/'+file['file'],'archive':'../../window-change-2025/'+file['file'],
                'status':'采用' if item['id']=='W01' else ('本轮不采用封窗' if item['id']=='W06' else '流程及历史归档'),'privacy':file.get('privacy','已入库公开材料')})
    model=[('M-A','89A当前建筑墙线','src/plan-layout.json'),('M-B','89B当前建筑墙线','src/apartments/b/plan-layout.json'),('M-C','65C当前建筑墙线','src/apartments/c/plan-layout.json'),
        ('M-S','项目环境布置数据','src/site-environment.json'),('M-R','三户型公示复审数据','references/phmt/plan-review-20261201/review-data.json')]
    commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    for id,title,file in model:
        link='https://github.com/aimspike/HangZhouPHMT/blob/'+commit+'/'+file
        sources.append({'id':id,'title':title,'publisher':'本项目派生数据','date':'2026-12-02','url':link,'repo':file,'archive':link,'status':'当前项目表达','privacy':'不含私人合同原照'})
        if id=='M-S':
            sources[-1].update(url=URL+'s/NUM-01.html',archive='../../building-number-20261202/site-environment.json')
    for s in sources:s['sha256']=sha(ROOT/s['repo']);s['bytes']=(ROOT/s['repo']).stat().st_size
    return sources


def layouts():
    review=read('references/phmt/plan-review-20261201/review-data.json')
    plans=[]
    for id in 'ABC':
        file='src/plan-layout.json' if id=='A' else f'src/apartments/{id.lower()}/plan-layout.json'
        d=read(file)
        if id=='A':
            config={'width':6.2,'depth':12.5,'offset':[0,0],'slab':[[1.7,0],[6.2,0],[6.2,12.5],[0,12.5],[0,2.9],[1.7,2.9]],
             'rooms':[{'id':r[0],'name':r[1],'x':r[2],'z':r[3],'w':r[4],'d':r[5]} for r in [
              ['living','客厅',0,2.9,3.2,3.5],['dining','餐厅',3.2,2.9,3,3.5],['hall','过道',1.8,6.4,2.6,1.8],['study','书房',1.7,.7,2.6,2.2],['kitchen','厨房',4.3,0,1.9,2.9],['bath','卫生间',0,6.4,1.8,1.8],['storage','储藏间',4.4,6.4,1.8,1.2],['master','主卧',0,8.2,3.2,3.6],['second','次卧',3.2,7.6,3,3.4],['balcony','生活阳台',3.2,11,3,1.5],['equipment1','南平台',0,11.8,3.2,.7],['equipment2','北平台',1.7,0,2.6,.7]]]}
            dims={k:v['values'] for k,v in d['dimensions'].items()}
        else:
            config=read(f'src/apartments/{id.lower()}/apartment.json');dims=review['plans']['ABC'.index(id)]['dims']
        plans.append({'id':id,'title':{'A':'89A边套','B':'89B中间套','C':'65C中间套'}[id],'page':8+'ABC'.index(id),'layout':d,'config':config,'dims':dims,'modelSource':file,'modelSha256':sha(ROOT/file)})
    return plans


def transform(p,box,mirror=False):
    x,y,w,h=box;c=p['config'];ox,oz=c['offset'];s=min(w/c['width'],h/c['depth']);left=x+(w-c['width']*s)/2;top=y+(h-c['depth']*s)/2
    def pt(a,b):return left+((c['width']-(a-ox)) if mirror else a-ox)*s,top+(b-oz)*s
    return pt,s


def segment(w,a,b):
    horizontal=w['a'][1]==w['b'][1]
    return [(w['a'][0]+v if horizontal else w['a'][0],w['a'][1] if horizontal else w['a'][1]+v) for v in [a,b]]


def draw_plan(p,mirror=False):
    id=p['id'];code=id+('-E' if mirror else '-W');d=Sheet(p['title']+' · 当前建筑平面'+('（左右镜像）' if mirror else ''),code,'毛坯建筑边界 / 无家具 / 外侧尺寸mm / A按当前用户修订；B/C保留900mm内衬墙')
    pt,s=transform(p,[140,185,810,685],mirror)
    c=p['config'];d.poly([pt(*v) for v in c['slab']],'#f4f5ef','none')
    for r in c['rooms']:
        a=pt(r['x'],r['z']);b=pt(r['x']+r['w'],r['z']+r['d'])
        fill='#edf2ee' if 'equipment' in r['id'] or r['id']=='balcony' else '#f1ece1' if r['id'] in ['living','dining','master','second','study'] else '#eaf1f2'
        d.rect(min(a[0],b[0]),a[1],abs(b[0]-a[0]),b[1]-a[1],fill)
    for wall in p['layout']['walls']:
        total=math.dist(wall['a'],wall['b']);cursor=0
        opens=sorted(wall.get('openings',[]),key=lambda o:o['a'])
        for o in opens+[{'a':total,'b':total,'kind':'end'}]:
            if o['a']>cursor:d.line(pt(*segment(wall,cursor,o['a'])[0]),pt(*segment(wall,cursor,o['a'])[1]),MUTED if wall.get('guard') else INK,max(1.5,wall['t']*s), '7 5' if wall.get('guard') else None,extra=f' data-wall="{wall["id"]}"')
            cursor=o['b']
        for o in opens:
            a,b=map(lambda v:pt(*v),segment(wall,o['a'],o['b']));iswin=o['kind']=='window';changed=bool(o.get('scheme'));color=GOLD if changed else BLUE
            if iswin or o['kind']=='sliding':
                dx,dy=b[0]-a[0],b[1]-a[1];length=math.hypot(dx,dy);nx,ny=-dy/length,dx/length
                for off in [-2.5,0,2.5]:d.line((a[0]+nx*off,a[1]+ny*off),(b[0]+nx*off,b[1]+ny*off),color,1.3,extra=f' data-opening="{o.get("sourceId",o.get("id",wall["id"]))}"')
                if o.get('lining'):
                    inward=1 if mirror else -1
                    d.line((a[0]+nx*9*inward,a[1]+ny*9*inward),(b[0]+nx*9*inward,b[1]+ny*9*inward),GOLD,3,'7 4',extra=' data-lining-mm="900"')
            else:d.line(a,b,GOLD,1.2,'6 4',extra=f' data-door-aperture="{o.get("sourceId",o.get("door",""))}"')
    for door in p['layout']['doors']:
        a=(door['start'],door['fixed']) if door['axis']=='x' else (door['fixed'],door['start'])
        b=(door['end'],door['fixed']) if door['axis']=='x' else (door['fixed'],door['end'])
        d.line(pt(*a),pt(*b),GOLD,1.7,'6 4',extra=f' data-current-door="{door["id"]}"')
    for n,b in enumerate(p['layout']['bearing']):
        d.line(pt(*b['a']),pt(*b['b']),RED,max(3,b['t']*s),extra=f' data-source-black="{id}-S{n+1:02}" data-confirmed-bearing="false"')
    for r in c['rooms']:
        x,y=pt(r['x']+r['w']/2,r['z']+r['d']/2);label=r['name'];small='equipment' in r['id']
        if small:label='北平台' if r['id']=='equipment2' else '南平台'
        if len(label)>3 and r['w']<1.6:label=label[:2]+'\n'+label[2:]
        if r['id']=='second' and id=='A':y+=38
        d.text(x,y,label,14 if small or r['id']=='storage' else 19,anchor='middle',weight=500)
    # Dimensions are source external chains, never room-net measurements.
    ox,oz=c['offset'];ww,hh=c['width'],c['depth']
    for side,values in p['dims'].items():
        pos=0;h=side in ['north','south']
        for val in values:
            aa=pt(ox+pos/1000 if h else ox+(0 if side=='west' else ww),oz+(0 if side=='north' else hh) if h else oz+pos/1000)
            bb=pt(ox+(pos+val)/1000 if h else ox+(0 if side=='west' else ww),oz+(0 if side=='north' else hh) if h else oz+(pos+val)/1000)
            if h:a=(aa[0],aa[1]+(-38 if side=='north' else 38));b=(bb[0],bb[1]+(-38 if side=='north' else 38));d.text((a[0]+b[0])/2,a[1]-8,str(val),15,anchor='middle')
            else:
                sign=(-1 if side=='west' else 1)*(-1 if mirror else 1);a=(aa[0]+sign*40,aa[1]);b=(bb[0]+sign*40,bb[1]);d.text(a[0]+sign*7,(a[1]+b[1])/2+5,str(val),15,anchor='end' if sign<0 else 'start')
            d.line(a,b,'#8ea5ab',1)
            for src,dst in [(aa,a),(bb,b)]:d.line(src,dst,'#b8c9cb',.7);d.line((dst[0]-3,dst[1]-3),(dst[0]+3,dst[1]+3),'#8ea5ab')
            pos+=val
    d.text(1050,170,'当前采用',24,weight=700)
    lines=[('户型',p['title']),('外侧总开间',f'{c["width"]:.2f}m'),('外侧总进深',f'{c["depth"]:.2f}m'),('改窗部位','客厅侧窗' if id=='A' else '主卧南窗'),('内衬墙','当前去墙落地窗' if id=='A' else '保留900mm内衬墙'),('生活阳台 / 设备平台','不新增封窗'),('结构标记','仅转录实黑，承重待核'),('门洞','显示建筑开口；成品门交付待核')]
    y=216
    for label,value in lines:d.text(1050,y,label,15,MUTED);y=d.wrap(1050,y+28,value,440,20)+23
    d.text(90,952,'图例：深色墙线  /  暗红实黑待核  /  蓝色既有门窗  /  赭色改窗与门洞  /  灰虚线开放围护',17)
    d.text(90,982,'门扇开启方向、净尺寸与墙厚不作为开发商交付定论；平台和房间色块不用于面积计算。',16,MUTED)
    d.sources([('W01',p['page']),('M-'+id,None)]);return d.end()


# Manual orthogonal tracing in the G01 page rendered at 1.2x and rotated 22.5deg.
# Coordinates describe image position, not survey coordinates. No generic model
# footprint or sales building-number mapping is substituted for G01.
SITE={
 'traceBasis':{'source':'G01','page':1,'renderScale':1.2,'renderRotationDeg':22.5,'units':'rectified-source-pixel','surveyCoordinates':False},
 'boundary':[[755,620],[1450,620],[1528,673],[1565,1368],[1490,1415],[775,1430]],
 'buildings':[
  {'id':'3','floors':24,'poly':[[877,754],[942,754],[942,740],[977,740],[977,756],[1020,756],[1020,770],[1040,770],[1040,751],[1078,751],[1078,832],[1045,832],[1045,849],[1018,849],[1018,841],[970,841],[970,850],[944,850],[944,841],[910,841],[910,830],[877,830]]},
  {'id':'4','floors':24,'poly':[[1205,750],[1260,750],[1260,735],[1292,735],[1292,749],[1333,749],[1333,766],[1350,766],[1350,750],[1398,750],[1398,836],[1365,836],[1365,851],[1340,851],[1340,843],[1290,843],[1290,850],[1266,850],[1266,842],[1233,842],[1233,830],[1205,830]]},
  {'id':'2','floors':24,'poly':[[857,1245],[887,1245],[887,1220],[936,1220],[936,1235],[977,1235],[977,1221],[1010,1221],[1010,1240],[1079,1240],[1079,1324],[1044,1324],[1044,1339],[1010,1339],[1010,1330],[960,1330],[960,1340],[932,1340],[932,1329],[891,1329],[891,1318],[857,1318]]},
  {'id':'1','floors':24,'poly':[[1233,1237],[1262,1237],[1262,1211],[1300,1211],[1300,1227],[1338,1227],[1338,1212],[1368,1212],[1368,1237],[1424,1237],[1424,1319],[1390,1319],[1390,1338],[1360,1338],[1360,1328],[1310,1328],[1310,1339],[1284,1339],[1284,1325],[1258,1325],[1258,1312],[1233,1312]]}],
 'facilities':[
  {'id':'F01','name':'公共配电用房','box':[1084,759,124,84]},
  {'id':'F02','name':'公共配电用房','box':[1080,1243,147,94]},
  {'id':'F03','name':'物业 / 社区配套','box':[1340,980,110,123]},
  {'id':'F04','name':'集中绿地\n601㎡（图注）','box':[952,985,330,90]},
  {'id':'F05','name':'体育健身场地\n225㎡（图注）','box':[789,1047,110,95]},
  {'id':'F06','name':'儿童活动场地\n100㎡（图注）','box':[1018,1382,170,35]},
  {'id':'F07','name':'幼儿活动场地\n60㎡（图注）','box':[1290,1375,87,40]}],
 'fireAreas':[[918,886,140,68],[1215,885,140,68],[899,1109,140,68],[1175,1107,140,68]],
 'entries':[{'id':'EN','name':'北侧车行口','point':[812,630]},{'id':'EE','name':'东侧人行口','point':[1558,1038]},{'id':'ES','name':'南侧车行口','point':[930,1420]},{'id':'EP','name':'南侧人行口','point':[1000,1420]}]
}

# G01 polygons keep their engineering identity. Final display numbers are a
# separate correspondence, with confidence and user/source provenance retained.
NUMBER_REVIEW=read('references/phmt/building-number-20261202/review.json')
for b in SITE['buildings']:
    match=next(r for r in NUMBER_REVIEW['mapping'] if r['engineeringId']==b['id'])
    b.update(engineeringId=b['id'],id=match['finalId'],numberingStatus=match['confidence'])
SITE['numberingReview']='NUM-01'
SITE['officialDoorplateMappingConfirmed']=False


def site_drawing(kind):
    title={'S01':'小区 · 当前总平面整理图','S02':'小区 · 交通、消防与配套定位','S03':'1—4号楼 · 首层外轮廓与定位'}[kind]
    d=Sheet(title,kind,'几何据G01；楼号分开配准 / 1号东北用户确认；2/3/4图面配准暂定 / 非实测坐标')
    def pt(x,y):return 120+(x-730)*.94,155+(y-590)*.94
    if kind=='S03':
        for i,b in enumerate(sorted(SITE['buildings'],key=lambda b:b['id'])):
            bx=70+i%2*760;by=160+i//2*395;xs=[v[0] for v in b['poly']];ys=[v[1] for v in b['poly']];s=1.7
            d.poly([(bx+70+(x-min(xs))*s,by+70+(y-min(ys))*s) for x,y in b['poly']],'#e5ece8',INK,3,extra=f'data-building="{b["id"]}"')
            d.text(bx,by,b['id']+'号楼'+(' · 用户确认' if b['id']=='1' else ' · 配准暂定')+' · 24层',25,weight=700);d.text(bx,by+315,'首层凹凸轮廓按G01概化；楼号另据NUM-01。',17,MUTED)
            d.text(bx,by+345,'公共核心、户号及标准层组合：尚无完整批准节点。',17,MUTED)
    else:
        d.rect(70,125,920,870,'#f4f6f1')
        d.poly([pt(*v) for v in SITE['boundary']],'#e8eee2','#93ad9c',2)
        # Road hierarchy is a diagram, not a fire-engine turning template.
        loop=[(811,717),(1459,717),(1505,770),(1518,1350),(1460,1385),(837,1385),(801,1355),(800,790),(811,717)]
        for a,b in zip(loop,loop[1:]):d.line(pt(*a),pt(*b),'#cbd4d1',26 if kind=='S01' else 34)
        for area in SITE['fireAreas']:
            a=pt(area[0],area[1]);d.rect(*a,area[2]*.94,area[3]*.94,'#eef3f2',BLUE,1.4,extra='data-fire-area="true"')
            d.text(a[0]+area[2]*.47,a[1]+area[3]*.47,'消防登高场地',13,BLUE,anchor='middle')
        for b in SITE['buildings']:
            d.poly([pt(*v) for v in b['poly']],'#d1ddd7',INK,2.3,extra=f'data-building="{b["id"]}"')
            xs=[v[0] for v in b['poly']];ys=[v[1] for v in b['poly']];a=pt(sum(xs)/len(xs),sum(ys)/len(ys));d.text(a[0],a[1]+4,b['id']+'号楼',24,anchor='middle',weight=700)
            d.text(a[0],a[1]+30,'24层',15,anchor='middle')
            d.text(a[0],a[1]+49,'用户确认' if b['id']=='1' else '配准暂定',12,anchor='middle')
        for f in SITE['facilities']:
            x,y,w,h=f['box'];a=pt(x,y);d.rect(*a,w*.94,h*.94,'#cadcc5' if f['id'] in ['F04','F05'] else '#dde7e5','#9bb0a5',1)
            if kind=='S02':label=f['id']
            else:label=f['name']
            d.text(a[0]+w*.47,a[1]+h*.47,label,13 if len(label)>7 else 15,anchor='middle')
        for e in SITE['entries']:
            a=pt(*e['point']);d.poly([(a[0],a[1]-9),(a[0]-8,a[1]+9),(a[0]+8,a[1]+9)],GOLD,'none');dx=-22 if e['id']=='ES' else 25 if e['id']=='EP' else 0
            d.text(a[0]+dx,a[1]+30,e['id'] if kind=='S02' else e['name'],14,anchor='middle')
        d.text(540,144,'北侧道路',21,MUTED,anchor='middle');d.text(538,990,'创智街',24,MUTED,anchor='middle')
        d.text(925,529,'诚\n业\n南\n路',21,MUTED,anchor='middle');d.text(80,580,'西\n侧\n公\n租\n房',19,MUTED,anchor='middle')
        d.text(1050,166,'定位与采用结果',24,weight=700);y=213
        lines=['北排：西2号楼，东1号楼。','南排：西3号楼，东4号楼。','1号东北：用户确认。','其余三栋：图面配准暂定。','四栋24层；尚缺正式门牌对照。'] if kind=='S01' else [f['id']+' '+f['name'].replace('\n',' ') for f in SITE['facilities']]+[e['id']+' '+e['name'] for e in SITE['entries']]
        for line in lines:y=d.wrap(1050,y,line,460,18)+13
        if kind=='S01':
            d.text(1050,503,'图例',23,weight=700)
            for i,(col,label) in enumerate([('#d1ddd7','住宅楼'),('#dde7e5','配电 / 社区配套'),('#cadcc5','绿地 / 活动场地'),('#cbd4d1','道路 / 消防交通'),('#eef3f2','消防登高场地')]):d.rect(1050,535+i*45,24,20,col);d.text(1090,553+i*45,label,18)
        d.text(1090,795,'N',22,weight=700);d.line((1062,858),(1084,805),INK,2);d.poly([(1084,805),(1070,820),(1086,827)],INK,'none')
        d.text(1110,835,'按G01指北示意',15,MUTED)
    d.sources([('G01',1),('BN01',None),('NUM-01',None)]);return d.end()


def unit_elevations(p):
    d=Sheet(p['title']+' · 四向门窗位置立面',p['id']+'-ELEV','按室外正视方向展开退台墙段；位置对应当前平面 / 普通窗竖向未获正式尺寸，以符号占位')
    c=p['config'];ox,oz=c['offset'];ww,hh=c['width'],c['depth']
    for i,side in enumerate(['north','south','west','east']):
        bx=55+i%2*790;by=160+i//2*410;d.text(bx,by,{'north':'北向','south':'南向','west':'西向','east':'东向'}[side],25,weight=700);d.rect(bx,by+25,705,255,'#f4f6f3','#cedbd6')
        d.line((bx+20,by+250),(bx+685,by+250),INK,2)
        for wall in p['layout']['walls']:
            hor=wall['a'][1]==wall['b'][1]
            for o in wall.get('openings',[]):
                if o['kind']!='window':continue
                a,b=segment(wall,o['a'],o['b']);mid=((a[0]+b[0])/2,(a[1]+b[1])/2)
                # Exterior direction is assigned from the audited public trace.
                if p['id']=='A':
                    target='north' if hor and mid[1]<3 else 'south' if hor else 'west'
                else:
                    sid=o.get('sourceId','');orig=read('references/phmt/plan-review-20261201/review-data.json')['plans']['ABC'.index(p['id'])];target=next(w['side'] for w in orig['windows'] if w['id']==sid)
                if target!=side:continue
                lo,hi=sorted([a[0]-ox,b[0]-ox] if hor else [a[1]-oz,b[1]-oz]);span=ww if hor else hh
                if side in ['north','east']:lo,hi=span-hi,span-lo
                x=bx+20+lo/span*665;w=max(16,(hi-lo)/span*665);changed=bool(o.get('scheme'));top=by+75 if changed else by+110;bottom=by+250 if changed else by+211
                d.rect(x,top,w,bottom-top,'#dfecf0',GOLD if changed else BLUE,2,extra=f'data-window-elevation="{o.get("sourceId",o.get("id",wall["id"]))}"')
                if changed:
                    for v in o.get('mullions',[0,1])[1:-1]:d.line((x+w*v,top),(x+w*v,bottom),BLUE,1.7)
                    for t in o.get('transoms',[]):d.line((x+w*t['from'],bottom-(bottom-top)*t['height']/2.2),(x+w*t['to'],bottom-(bottom-top)*t['height']/2.2),BLUE,1.7)
                    if o.get('lining'):d.rect(x,bottom-65,w,65,'#e3cdaa','none',extra='fill-opacity=".55" data-lining-mm="900"')
                else:d.text(x+w/2,top+55,'?',17,anchor='middle')
        entry=next(o for o in p['layout']['doors'] if o.get('entry'))
        entry_side='east' if p['id']=='A' else 'north'
        if side==entry_side:
            horizontal=entry['axis']=='x';span=ww if horizontal else hh;origin=ox if horizontal else oz
            lo,hi=entry['start']-origin,entry['end']-origin
            if side in ['north','east']:lo,hi=span-hi,span-lo
            x=bx+20+lo/span*665;w=(hi-lo)/span*665
            d.rect(x,by+75,w,175,'#e6edf0',BLUE,2,extra='data-entry-elevation="true"');d.text(x+w/2,by+154,'入户',14,anchor='middle')
        d.text(bx,by+316,'蓝色窗仅定位；“?”表示窗高、窗台、分格待正式窗表。',16,MUTED)
        d.text(bx,by+347,'南侧生活阳台及设备平台保持开放，不追加封窗。',16,MUTED)
    d.sources([('W01',p['page']),('M-'+p['id'],None)]);return d.end()


def window_details(plans):
    d=Sheet('三户型 · 当前变更窗立面与内侧', 'W-CURRENT','仅呈现当前采用表达 / A去内衬墙；B/C保留900mm内衬墙 / 窗顶约2.20m为模型比例值')
    for i,p in enumerate(plans):
        x=60+i*520;y=200;op=next(o for w in p['layout']['walls'] for o in w.get('openings',[]) if o.get('scheme'));d.text(x,y,p['title'],25,weight=700)
        d.rect(x,y+55,450,390,'#e1eff1',BLUE,3)
        for v in op.get('mullions',[0,1])[1:-1]:d.line((x+450*v,y+55),(x+450*v,y+445),BLUE,2.5)
        for t in op.get('transoms',[]):d.line((x+450*t['from'],y+445-390*t['height']/2.2),(x+450*t['to'],y+445-390*t['height']/2.2),BLUE,2.5)
        if op.get('lining'):d.rect(x,y+445-390*.9/2.2,450,390*.9/2.2,'#e3cba6','none',extra='fill-opacity=".70" data-lining-mm="900"')
        lines=['客厅侧窗；宽幅通高＋窄列上下格。','当前室内无窗下墙 / 内衬墙。','此项包含用户去墙修订。'] if p['id']=='A' else ['主卧南窗；按当前模型分格示意。','内侧保留900mm高内衬墙。','外侧扩窗与内侧矮墙分开理解。']
        yy=y+500
        for line in lines:yy=d.wrap(x,yy,line,450,19)+17
    d.text(60,932,'所有窗净高、框材、玻璃、开启扇、排水防渗及安全节点，以正式门窗深化和交付资料为准。',20)
    d.sources([('W01',8),('W01',9),('W01',10),('M-A',None),('M-B',None),('M-C',None)]);return d.end()


def tower_elevations(number):
    d=Sheet(f'{number}号楼 · 外立面整理示意',f'T{number}-E','楼号沿用W01公示；地理配准另见NUM-01 / 北立面缺件 / 非施工立面 / 四栋24层据G01')
    for i,side in enumerate(['south','east','west','north']):
        bx=70+i*385;top=210;bottom=889;w=290 if side in ['south','north'] else 185;xx=bx+(290-w)/2
        d.text(bx+145,160,{'south':'南立面 · 形态示意','east':'东立面 · 形态示意','west':'西立面 · 对称示意','north':'北立面 · 资料待补'}[side],20,anchor='middle',weight=700)
        d.rect(xx,top,w,bottom-top,'#f4f4ee',INK,1.5,extra=f'data-building="{number}" data-direction="{side}" data-confirmed-construction="false"')
        pitch=(bottom-top)/24
        for floor in range(1,25):
            y=bottom-floor*pitch;d.line((xx,y),(xx+w,y),'#bdc9c8',1,extra=f' data-storey="{floor}"')
            if floor in [1,6,12,18,24]:d.text(xx-8,y+pitch*.72,str(floor),13,MUTED,anchor='end')
            if floor>1 and side!='north':
                cols=6 if side=='south' else 2
                for col in range(cols):
                    margin=9 if side=='south' else 18;x=xx+margin+col*(w-2*margin)/cols;cw=(w-2*margin)/cols*.73
                    d.rect(x,y+pitch*.18,cw,pitch*.62,'#c5d9df',BLUE,.6)
                    if side=='south' and col in [0,5]:d.rect(x,y+pitch*.55,cw,pitch*.26,'#e8eee9',MUTED,.45)
                if side=='south':
                    for v in [.33,.67]:d.line((xx+w*v,y),(xx+w*v,y+pitch),'#a6aead',3)
        # W01's crown is a curved metal feature; it is deliberately schematic.
        d.line((xx+6,top-15),(xx+w-6,top-15),'#9ca8a9',6)
        d.parts.append(f'<path d="M{xx+18},{top-16} Q{xx+w/2},{top-47} {xx+w-18},{top-16}" fill="none" stroke="#9ca8a9" stroke-width="5"/>')
        if side=='north':
            d.rect(xx+8,top+130,w-16,310,'#f7f8f5','none');d.wrap(xx+24,top+180,'未取得完整北立面。\n仅列24层体量。\n不推定北窗、连廊、\n机房或门的位置。',w-48,19,MUTED)
        else:
            # Ground-floor canopy/peripheral masses differ by building.
            d.rect(xx-10,bottom-pitch*.85,w+20,pitch*.85,'#d9dfda',INK,1.2)
            if number in ['1','4']:d.line((xx-16,bottom-pitch*.9),(xx+w+20,bottom-pitch*.9),MUTED,3)
            else:d.line((xx-3,bottom-pitch*1.05),(xx+w+12,bottom-pitch*1.05),MUTED,3)
        d.text(bx+145,940,'开间、窗格与首层轮廓仅概化',15,MUTED,anchor='middle')
        d.text(bx+145,970,'不标无依据的竖向 / 水平净尺寸',15,MUTED,anchor='middle')
    d.sources([('G01',1),('W01',int(number)+1),('W01',11+int(number))]);return d.end()


def shared_facade():
    d=Sheet('1—4号楼 · 合并外墙做法与首层差异','E-COMMON','相同材料和主楼构件统一图示 / 各栋首层裙房与雨棚保留差异，不判定整栋立面完全相同')
    # Three-storey schematic derived from the published palette and hierarchy.
    x,y,w,h=70,220,820,610;d.rect(x,y,w,h,'#efeee8',INK,2)
    for floor in range(3):
        yy=y+floor*200
        for col in range(4):d.rect(x+25+col*200,yy+30,150,135,'#c4d7df',BLUE,2)
        d.rect(x,yy+172,w,26,'#d8dcd7',MUTED,1)
        for col in [0,3]:d.rect(x+25+col*200,yy+110,150,55,'#e0e7e2',MUTED,1)
    for xx in [x+190,x+600]:d.rect(xx,y-10,19,h+10,'#b6c0bf',MUTED,1)
    labels=[('米白色水包水涂料','#efeee8'),('浅灰色水包水涂料','#d8dcd7'),('中灰色铝型材线条','#7d898c'),('银灰色铝板','#b6c0bf'),('银灰色金属漆','#a7afb0'),('浅灰色金属网','#ccd2ce')]
    d.text(990,180,'合并采用的材料 / 构件',25,weight=700)
    for i,(label,color) in enumerate(labels):d.rect(990,220+i*62,34,28,color,INK,.5);d.text(1045,242+i*62,label,20)
    d.text(990,660,'各栋保留的差异',24,weight=700)
    yy=702
    for line in ['1号楼：首层裙房、门厅雨棚。','2号楼：首层入口及雨棚。','3号楼：首层轮廓、南侧裙房。','4号楼：首层弧形裙房、雨棚。']:
        d.text(990,yy,line,18);yy+=44
    d.text(70,920,'阳台 / 设备平台：保持开放围护；不把后续业主封窗选项画入当前建筑立面。',20)
    d.text(70,963,'本图合并的是共用材料做法；材料交付及首层具体节点仍应与正式图纸核对。',18,MUTED)
    d.sources([('W01',6),('W01',7),('W01',12),('W01',13),('W01',14),('W01',15)]);return d.end()


CSS='''*{box-sizing:border-box}body{margin:0;color:#243c48;background:#edf1ed;font:16px/1.75 "Microsoft YaHei",sans-serif}a{color:#236f89;text-underline-offset:3px;overflow-wrap:anywhere}header{padding:35px max(18px,calc((100% - 1120px)/2));background:#203e47;color:#fff}h1{font-size:34px;line-height:1.4;margin:12px 0}header p{color:#d5e2de}nav{max-width:1122px;margin:22px auto;padding:0 15px;display:flex;flex-wrap:wrap;gap:10px 24px}.report{max-width:1122px;margin:auto}.sheet{width:1122px;max-width:100%;height:793px;background:white;position:relative;padding:28px 38px;margin:20px auto;overflow:hidden;break-after:page}.sheet:last-child{break-after:auto}.sheet h2{font-size:25px;margin:4px 0 19px;line-height:1.4;border-bottom:2px solid #458172;padding-bottom:12px}.sheet p{font-size:15px}.sheet table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.7;table-layout:fixed}.sheet td,.sheet th{padding:12px 10px;text-align:left;border-bottom:1px solid #dae2dc;vertical-align:top;overflow-wrap:anywhere}.sheet th{background:#edf3ee}.sheet .two{display:grid;grid-template-columns:1fr 1fr;gap:30px}.sheet footer{position:absolute;bottom:15px;left:38px;right:38px;border-top:1px solid #d7e0d8;padding-top:6px;font-size:11px;color:#627d7f}.drawing-sheet{padding:22px 25px}.drawing-sheet h2{font-size:22px;margin-bottom:2px}.drawing-sheet img{display:block;width:100%;height:610px;object-fit:contain}.source-line{font-size:12px!important;margin:3px 7px!important;line-height:1.7}.callout{background:#eef4ee;border-left:3px solid #4a806b;padding:18px 22px;margin:20px 0}.inventory{max-width:1280px;margin:25px auto;background:#fff;padding:25px}.inventory table{border-collapse:collapse;width:100%;font-size:13px}.inventory td,.inventory th{padding:10px;border-bottom:1px solid #d6dfda;text-align:left}.table-wrap{overflow-x:auto}input,select,button{font:inherit;padding:9px;border:1px solid #a8bcb0;border-radius:3px}.tools{display:flex;gap:15px;flex-wrap:wrap;margin:20px 0}.muted{color:#687f80}a:focus-visible,button:focus-visible,input:focus-visible{outline:3px solid #bd852d}#counts{margin:15px 0}body>footer{max-width:1122px;margin:25px auto;padding:15px;font-size:13px}@media(max-width:700px){h1{font-size:27px}.report{margin:10px}.sheet{height:auto;padding:20px 15px;overflow:visible}.sheet h2{font-size:23px}.sheet .two{grid-template-columns:1fr}.sheet table{display:block;overflow-x:auto;table-layout:auto}.sheet td,.sheet th{min-width:125px}.sheet footer{position:static;margin-top:20px}.drawing-sheet img{height:auto}.inventory{margin:15px 10px;padding:16px}.source-line{font-size:13px!important}}@page{size:A4 landscape;margin:0}@media print{html,body{margin:0;background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}header,nav,body>footer{display:none}.report{margin:0;max-width:none}.sheet{width:297mm;max-width:none;height:210mm;margin:0;box-shadow:none}}'''


def html_shell(title,body):return '<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+esc(title)+'</title><style>'+CSS+'</style></head><body>'+body+'</body></html>'
def table(headers,rows):return '<table><thead><tr>'+''.join('<th>'+esc(c)+'</th>' for c in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+c+'</td>' for c in row)+'</tr>' for row in rows)+'</tbody></table>'


def inventory(sources):
    known={s['repo']:s for s in sources};entries=[]
    for p in sorted((ROOT/'references').rglob('*')):
        if not p.is_file() or NAME in p.parts:continue
        rel=p.relative_to(ROOT).as_posix();s=known.get(rel);suffix=p.suffix.lower()
        cls='原始资料' if s and not s['id'].startswith('M-') else '装修参考' if 'interior/' in rel else '既有派生图册' if any(v in rel for v in ['floor-plans/','room-plans-2025/','plan-review-20261201/']) else '预览及目录' if 'preview' in rel or suffix in ['.md','.json','.csv','.html'] else '其他公开参考'
        payload=inventory_bytes(p)
        entries.append({'path':rel,'category':cls,'sourceId':s['id'] if s else '', 'title':s['title'] if s else p.name,'status':s['status'] if s else '归档保留','bytes':len(payload),'sha256':hashlib.sha256(payload).hexdigest(),'href':'s/'+s['id']+'.html' if s else 'https://github.com/aimspike/HangZhouPHMT/blob/main/'+rel})
    groups={}
    for e in entries:groups.setdefault(e['sha256'],[]).append(e['path'])
    jsonwrite(LIB/'material-inventory.json',{'date':'2026-12-02','scope':'全部已公开references文件；不含.local/work和被撤下私人原照','hashMode':'UTF-8 text uses LF line endings; binary uses exact bytes','entries':entries,'duplicateGroups':[v for v in groups.values() if len(v)>1]})
    with (LIB/'material-inventory.csv').open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.writer(f,lineterminator='\n');writer.writerow(['分类','来源编号','名称','采用状态','仓库路径','字节数','SHA256','短来源入口']);writer.writerows([[e[k] for k in ['category','sourceId','title','status','path','bytes','sha256','href']] for e in entries])
    rows=''.join('<tr data-category="'+esc(e['category'])+'"><td>'+esc(e['category'])+'</td><td>'+esc(e['sourceId'])+'</td><td><a href="'+e['href']+'">'+esc(e['title'])+'</a><br><span class="muted">'+esc(e['path'])+'</span></td><td>'+esc(e['status'])+'</td><td>'+str(e['bytes'])+'</td></tr>' for e in entries)
    body='<header><small>PHMT / MATERIAL REGISTER</small><h1>资料总目录</h1><p>既有公开资料按用途和采用状态登记；相同字节识别为重复，文件原位保留。报告正文只保留最终结果。</p></header><nav><a href="./">当前图册</a><a href="material-inventory.csv" download>CSV目录</a><a href="material-inventory.json">含哈希的完整目录</a></nav><main class="inventory"><div class="tools"><input id="q" placeholder="搜索名称、编号或路径" aria-label="搜索资料"><select id="cat" aria-label="按分类筛选"><option value="">全部分类</option>'+''.join('<option>'+esc(c)+'</option>' for c in sorted({e['category'] for e in entries}))+'</select></div><p id="counts" role="status"></p><div class="table-wrap"><table><thead><tr><th>分类</th><th>来源</th><th>名称 / 位置</th><th>采用状态</th><th>字节数</th></tr></thead><tbody>'+rows+'</tbody></table></div></main><script>const rows=[...document.querySelectorAll("tbody tr")],q=document.querySelector("#q"),cat=document.querySelector("#cat");function filter(){let n=0;for(const r of rows){r.hidden=!(r.textContent.toLowerCase().includes(q.value.toLowerCase())&&(!cat.value||r.dataset.category===cat.value));if(!r.hidden)n++}document.querySelector("#counts").textContent=`显示 ${n} / ${rows.length} 项`}q.oninput=filter;cat.onchange=filter;filter();</script>'
    write(LIB/'inventory.html',html_shell('璞荟铭庭资料总目录',body));return entries


def source_pages(sources):
    for s in sources:
        body='<header><small>PHMT / SOURCE '+s['id']+'</small><h1>'+esc(s['title'])+'</h1></header><main class="inventory"><p>'+esc(s['publisher'])+' · '+esc(s['date'])+'</p><p>采用状态：'+esc(s['status'])+'</p><p><a id="archive" href="'+esc(s['archive'])+'">打开已归档公开原件 ↗</a></p><p><a href="'+esc(s['url'])+'">原始发布出处 ↗</a></p><p class="muted">公开副本SHA256：'+s['sha256']+'</p><p>'+esc(s['privacy'])+'</p><p><a href="../">返回当前图册</a> · <a href="../inventory.html">全部资料目录</a></p></main><script>const n=new URLSearchParams(location.search).get("p");if(n&&/^\\d+$/.test(n)){const a=document.querySelector("#archive");a.href+="#page="+n;a.textContent="打开归档原件第"+n+"页 ↗"}</script>'
        write(LIB/'s'/f'{s["id"]}.html',html_shell(s['id']+' 来源',body))


def build():
    LIB.mkdir(parents=True,exist_ok=True);sources=registry();plans=layouts();entries=inventory(sources);source_pages(sources)
    specs=[]
    def add(code,title,content,src,note):
        write(LIB/'drawings'/f'{code}.svg',content);specs.append({'id':code,'title':title,'svg':f'drawings/{code}.svg','png':f'drawings/{code}.png','sources':[{'id':id,'page':page} for id,page in src],'note':note})
    for id,title in [('S01','小区当前总平'),('S02','小区交通消防配套'),('S03','四栋首层外轮廓')]:add(id,title,site_drawing(id),[('G01',1),('BN01',None),('NUM-01',None)],'G01仅用于几何/24层；1号东北由用户确认，2/3/4为销售图配准暂定；非实测坐标。')
    for p in plans:
        for mirror in [False,True]:
            code=p['id']+('-E' if mirror else '-W');add(code,p['title']+('镜像平面' if mirror else '当前平面'),draw_plan(p,mirror),[('W01',p['page']),('M-'+p['id'],None)],'建筑墙线采用当前项目共同数据；门洞、窗宽、墙厚为近似。承重待正式结构图确认。')
    for p in plans:add(p['id']+'-ELEV',p['title']+'四向门窗立面',unit_elevations(p),[('W01',p['page']),('M-'+p['id'],None)],'不同退台墙面按方向展开；普通窗高度未定，不作施工立面。')
    add('W-CURRENT','三户型当前变更窗',window_details(plans),[('W01',8),('W01',9),('W01',10),('M-A',None),('M-B',None),('M-C',None)],'A含用户去墙修订；B/C保留900mm内衬墙；窗顶约2.20m仅模型比例值。')
    for n in '1234':add('T'+n+'-E',n+'号楼四向立面',tower_elevations(n),[('G01',1),('W01',int(n)+1),('W01',11+int(n))],'南向/侧向以公示效果归整；北向仅列已知体量，不推定未取得的门窗布置。')
    add('E-COMMON','四栋合并外墙做法',shared_facade(),[('W01',6),('W01',7),('W01',12),('W01',13),('W01',14),('W01',15)],'只合并共用材料与构件；首层裙房、雨棚和各栋图保留独立对应。')
    pages=[]
    def page(title,body,cls=''):pages.append(f'<section class="sheet {cls}" data-title="{esc(title)}"><h2>{esc(title)}</h2>{body}</section>')
    page('璞荟铭庭 · 当前平面与外立面图册','<p style="font-size:24px;color:#527a6b;margin:30px 0">三类户型及镜像 / 小区总平 / 四栋外立面 / 2026.12.02</p>'+table(['对象','当前采用结果','来源'],[['住宅楼','1—4号楼，均地上24层',source_link('G01',1)],['楼号位置','北排西2东1；南排西3东4。1号东北用户确认，其余配准暂定。',source_link('BN01')+' · '+source_link('NUM-01')],['户型','89A边套、89B中间套、65C中间套及左右镜像',source_link('W01',8)+' · '+source_link('W01',9)+' · '+source_link('W01',10)],['外窗','A当前去墙落地窗；B/C保留900mm内衬墙',source_link('M-A')+' · '+source_link('M-B')+' · '+source_link('M-C')],['阳台 / 设备平台','保持开放围护，不纳入拟新增封窗',source_link('W01')]])+'<div class="callout">本册只展示最终采用结果及重绘图。原始材料通过简短来源链接查阅，不在正文重复铺图。资料总目录独立提供。</div>')
    page('图纸目录与采用口径','<div class="two"><div><h3>平面图</h3><p>S01 小区总平；S02 交通、消防与配套；S03 四栋首层外轮廓。</p><p>A-W/A-E、B-W/B-E、C-W/C-E：三类户型与左右镜像。A-W对应当前项目西边套；B/C-W为W01原图方向。</p><h3>立面图</h3><p>A/B/C-ELEV：单户门窗四向展开；W-CURRENT：当前变更窗；T1—T4-E：各栋四向整理；E-COMMON：合并外墙做法。</p></div><div><h3>精度与适用范围</h3><p>小区和楼栋轮廓按G01正交概化。户型墙线直接使用当前项目共同数据；外侧尺寸链来自图纸，净尺寸和墙厚未实测。</p><p>暗红标记只转录实黑区域，承重属性待正式结构图。图册不形成可拆改墙清单。</p><p>24层有官方依据；3.00m层高、2.80m净高及约2.20m窗顶是模型值，未认定开发商标注尺寸。</p><p>各栋北立面缺完整正投影图，图上保留缺件标识；不补造窗格或门位。</p></div></div><div class="callout">相同外墙材料和主楼构件合并到E-COMMON；四栋首层、裙房及雨棚保留各自对应。整栋不以“看起来相同”认定为相同施工图。</div><p>来源：'+source_link('G01',1)+' · '+source_link('W01')+' · '+source_link('M-R')+'</p>')
    for s in specs:
        links=' · '.join(source_link(v['id'],v['page']) for v in s['sources'])
        page(s['id']+' · '+s['title'],f'<img src="{s["svg"]}" alt="{esc(s["title"])}"><p class="source-line">出处：{links}　　<a href="{s["svg"]}" download>SVG</a> · <a href="{s["png"]}" download>PNG</a></p><p class="source-line">{esc(s["note"])}</p>','drawing-sheet')
    page('采用结论与交付核对项目',table(['项目','当前结论','还需对应的正式资料'],[['小区与楼层','四栋24层及几何采用G01；1号东北用户确认，2/3/4配准暂定。','完整测量坐标、各栋最终门牌对应'],['户型建筑','采用三类独立墙线及镜像；A去内衬墙，B/C保留。','门窗表、实测净尺寸、批准变更及竣工节点'],['承重 / 结构','保留原图实黑待核标记。','结构平面、墙柱表和结构变更'],['开发商门窗','建筑外窗与入户门作为交付核对项，套内门洞单列。','门框门扇、玻璃五金、性能、安装责任和合同交付标准'],['外立面','共用外墙做法合并；首层裙房与雨棚分栋对应。','四向施工立面，尤其北立面与机房、首层细部']])+'<p class="source-line">出处：'+source_link('G01',1)+' · '+source_link('W01')+' · '+source_link('M-R')+'</p><div class="callout">本册“当前”指项目当前采用表达，不是对未取得资料的竣工验收认定。所有原始数据只从来源短链接进入。</div>')
    total=len(pages)
    pages=[p.replace('</section>',f'<footer>璞荟铭庭 · 当前图册 · 2026-12-02　{n+1} / {total}</footer></section>') for n,p in enumerate(pages)]
    header='<header><small>PHMT / CURRENT DRAWING ATLAS</small><h1>现在的户型、小区与楼栋立面</h1><p>只保留当前采用结果；原始出处以简短链接呈现。</p></header>'
    nav='<nav><a href="current-atlas.pdf" target="_blank" rel="noopener">完整图册 PDF ↗</a><a href="current-atlas.zip" download>全部重绘图 ZIP</a><a href="inventory.html">资料总目录</a><a href="manifest.json">图纸数据目录</a><a href="README.md">文字说明</a><a href="s/NUM-01.html">楼号与原总平问题记录</a></nav>'
    write(LIB/'index.html',html_shell('璞荟铭庭当前图册',header+nav+'<main class="report">'+''.join(pages)+'</main><footer>原始资料在原资料库保留，通过图下来源编号打开；正文不内嵌原图或历史数据。所有来源链接均可追溯到发布方及已归档公开副本。</footer>'))
    manifest={'date':'2026-12-02','title':'璞荟铭庭当前平面与外立面图册','baselineCommit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),'reportPages':total,'drawings':specs,'sources':sources,'plans':plans,'site':SITE,'inventoryCount':len(entries),'originalDataInReport':False,'sourceLinkStyle':'short identifiers with separate source landing pages','bearingConfirmed':False,'buildingFloorCount':24,'furnitureIncluded':False,'runtimeChanged':True,'runtimeChangeScope':'building-number positions/source semantics only; interior geometry and bakes unchanged'}
    jsonwrite(LIB/'manifest.json',manifest)
    write(LIB/'README.md',f'# 璞荟铭庭当前平面与外立面图册\n\n[在线图文](index.html) · [{total}页PDF](current-atlas.pdf) · [重绘SVG/PNG包](current-atlas.zip) · [全部资料目录](inventory.html)\n\n2026-12-02。{len(specs)}张SVG及PNG，含三类户型和镜像、小区总平与消防配套、四栋首层外轮廓、各栋四向立面及合并外墙做法。\n\n报告只保留最终采用结果；原件、原始数据和长网址通过图下简短来源编号查阅，不嵌入正文。\n\n- G01：仅采用几何、24层、小区轮廓和配套；工程编号不得直接作为最终楼号。\n- BN01 / NUM-01：当前采用北排西2东1、南排西3东4；1号东北用户确认，其余图面配准暂定。原图编号用途问题单独记录，尚缺正式门牌对照。\n- W01：三类原始户型、外窗方案、各栋外立面和共用外墙做法。\n- M-A/B/C：当前项目的独立米制建筑墙线；A去内衬墙，B/C保留900mm内衬墙；平台均不封窗。\n- 北立面缺完整正投影资料，只显示已知体量，不编造门窗。全部立面为资料整理示意，不是施工图。\n- 结构标记仅转录实黑，承重性质待结构图；外窗、入户门与套内洞口交付分别核对。\n\n资料目录共{len(entries)}项，登记路径、SHA256、类别与采用状态，重复字节只标记、不删除原件。新包不复制私人合同或已撤下原件，本轮仅同步三维楼号位置，不改室内建筑及烘焙，赞赏码保留。\n\n重建：`python scripts/build_current_atlas.py` → `node scripts/export-current-atlas.cjs` → `python scripts/build_current_atlas.py --finalize`。\n')
    print(json.dumps({'pages':total,'drawings':len(specs),'inventory':len(entries),'sources':len(sources)}))


def finalize():
    data=json.loads((LIB/'manifest.json').read_text(encoding='utf-8'));pdf=PdfReader(LIB/'current-atlas.pdf');assert len(pdf.pages)==data['reportPages'];out=PdfWriter();out.append(pdf,import_outline=False)
    out.add_outline_item('采用结果',0);out.add_outline_item('图纸目录',1)
    for i,d in enumerate(data['drawings']):out.add_outline_item(d['id']+' '+d['title'],i+2)
    out.add_outline_item('交付核对',data['reportPages']-1);out.add_metadata({'/Title':data['title'],'/Author':'PHMT Library','/Subject':'Final adopted data only; short source links'})
    with (LIB/'current-atlas.pdf').open('wb') as f:out.write(f)
    files=sorted(p for p in LIB.rglob('*') if p.is_file() and p.name not in ['current-atlas.zip','assets.sha256.json'])
    hashes={p.relative_to(LIB).as_posix():sha(p) for p in files};jsonwrite(LIB/'assets.sha256.json',hashes)
    with zipfile.ZipFile(LIB/'current-atlas.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in files+[LIB/'assets.sha256.json']:
            info=zipfile.ZipInfo(NAME+'/'+p.relative_to(LIB).as_posix(),(2026,12,2,0,0,0));z.writestr(info,p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
    shutil.copytree(LIB,PUBLIC,dirs_exist_ok=True);print(json.dumps({'resources':len(files)+2,'pdfPages':len(pdf.pages),'zipBytes':(LIB/'current-atlas.zip').stat().st_size}))


if __name__=='__main__':
    args=argparse.ArgumentParser();args.add_argument('--finalize',action='store_true')
    if args.parse_args().finalize:finalize()
    else:build()

"""Detailed source-traced site plates; annotations stay outside linework."""
import re
from atlas_drafting import INK,GREY,LIGHT,BLUE,AMBER

def trace_path(path,pt):
    values=list(re.finditer(r'-?\d+(?:\.\d+)?',path));out=[];last=0
    for i in range(0,len(values),2):
        a,b=values[i:i+2];x,y=pt(float(a[0]),float(b[0]));out.extend([path[last:a.start()],f'{x:.3f}',path[a.end():b.start()],f'{y:.3f}']);last=b.end()
    return ''.join(out)+path[last:]

def components(d,b,pt,scale,protected=False):
    d.group('podium-'+b['id'])
    for n,poly in enumerate(b['podiums']):
        d.poly([pt(*q) for q in poly],'#e9edef',GREY,.85,extra=f'data-source-feature="{b["id"]}-podium-{n}"'+(' data-protected-content="true"' if protected else ''))
    d.close();d.group('tower-'+b['id'])
    d.poly([pt(*q) for q in b['poly']],'#fff',INK,1.65,extra=f'data-building="{b["id"]}" data-engineering-id="{b["engineeringId"]}"'+(' data-protected-content="true"' if protected else ''))
    d.close();d.group('stairs-'+b['id'])
    for n,(x,y,w,h,axis) in enumerate(b['stairs']):
        a=pt(x,y);d.rect(*a,w*scale,h*scale,'#fff',INK,.85,extra=f'data-source-stair="{b["id"]}-{n}"')
        if axis=='vertical':
            for i in range(1,15):
                yy=y+h*i/15
                d.line(pt(x,yy),pt(x+w*.37,yy),GREY,.5);d.line(pt(x+w*.63,yy),pt(x+w,yy),GREY,.5)
            d.line(pt(x+w*.37,y),pt(x+w*.37,y+h),GREY,.7);d.line(pt(x+w*.63,y),pt(x+w*.63,y+h),GREY,.7)
        else:
            for i in range(1,15):
                xx=x+w*i/15;d.line(pt(xx,y),pt(xx,y+h*.37),GREY,.5);d.line(pt(xx,y+h*.63),pt(xx,y+h),GREY,.5)
            d.line(pt(x,y+h*.37),pt(x+w,y+h*.37),GREY,.7);d.line(pt(x,y+h*.63),pt(x+w,y+h*.63),GREY,.7)
    d.close()

def draw_site(self,kind):
    titles={'S01':'小区总平面 · 原图线位复核','S02':'小区总平面 · 消防、交通与配套','S03':'四栋首层 · 主楼、配套及楼外梯'}
    d=self.plate(titles[kind],kind,'G01原图分项转绘  /  楼号按NUM-01另行对应  /  图像坐标整理，不作为测量或施工图',side=kind!='S03')
    site=self.site
    if kind=='S03':
        for i,b in enumerate(sorted(site['buildings'],key=lambda b:b['id'])):
            x=60+i%2*770;y=185+i//2*390
            d.caption(x,y,b['id']+'号楼 · '+{'1':'东北','2':'西北','3':'西南','4':'东南'}[b['id']],f'G01工程{b["engineeringId"]}号 / 主楼24层；浅灰为低层配套')
            allpts=b['poly']+[q for poly in b['podiums'] for q in poly]
            for sx,sy,w,h,_ in b['stairs']:allpts.extend([[sx,sy],[sx+w,sy+h]])
            minx=min(q[0] for q in allpts);maxx=max(q[0] for q in allpts);miny=min(q[1] for q in allpts)
            scale=1.3;left=x+350-(maxx-minx)*scale/2;top=y+95
            def pt(a,b):return left+(a-minx)*scale,top+(b-miny)*scale
            components(d,b,pt,scale,True)
            # Callouts are in a separate strip, with discrete leaders into the
            # source features. Never place descriptive text over the outline.
            for n,(name,q) in enumerate(b['features']):
                xx=x+70+n*165;yy=y+67;dest=pt(*q)
                d.text(xx,yy,name,14.5,GREY,anchor='middle',role='feature-callout')
                d.path(f'M{xx},{yy+7} L{xx},{top-10} L{dest[0]:.3f},{top-10} L{dest[0]:.3f},{dest[1]:.3f}',stroke='#a5afb4',width=.6)
                d.rect(dest[0]-1.8,dest[1]-1.8,3.6,3.6,BLUE,'none')
            d.text(x,y+341,'1号东北用户确认。' if b['id']=='1' else '当前楼号为图面配准暂定；尚缺正式门牌对照。',14,AMBER,role='caption')
        d.text(60,944,'各图同一图面比例与朝向（指北见S01）；转录可辨轮廓与楼外梯，不推定套内墙、门窗或净尺寸。中央配套见S02。',14,GREY)
        d.sources([('G01',1),('BN01',None),('NUM-01',None)]);return d.end()
    scale=.79
    def pt(x,y):return 210+(x-740)*scale,221+(y-610)*scale
    d.group('site-boundary');d.poly([pt(*q) for q in site['boundary']],'#f8faf7',INK,1.55,extra='data-site-boundary="true"');d.close()
    d.group('source-traffic-edges')
    for n,path in enumerate(site['roadEdges']):d.path(trace_path(path,pt),stroke=BLUE if kind=='S02' else '#9ba8ad',width=1.05,extra=f'data-traced-road-edge="{n}"')
    d.close();d.group('parking')
    x,y,w,h=site['parking']['box'];a=pt(x,y);d.rect(*a,w*scale,h*scale,'white',GREY,.7,extra='data-source-parking="15"')
    for i in range(1,15):d.line(pt(x+w*i/15,y),pt(x+w*i/15,y+h),GREY,.65)
    d.text(a[0]-9,a[1]+h*scale/2+5,'P1',13,BLUE,anchor='end',role='site-label');d.close()
    d.group('ramps')
    for r in site['ramps']:
        d.poly([pt(*q) for q in r['poly']],'#edf1f2',GREY,.8,extra=f'data-source-ramp="{r["id"]}"')
        d.line(pt(*r['poly'][0]),pt(*r['poly'][2]),GREY,.8);d.line(*[pt(*q) for q in r['split']],GREY,.7)
        xs=[q[0] for q in r['poly']];ys=[q[1] for q in r['poly']]
        q=pt((min(xs)+max(xs))/2,(min(ys)+max(ys))/2);d.text(q[0],q[1]-9,r['id'],13,BLUE,anchor='middle',role='site-label')
    d.close();d.group('fire-platforms')
    for n,(x,y,w,h) in enumerate(site['fireAreas'],1):
        a=pt(x,y);d.rect(*a,w*scale,h*scale,'white',BLUE,1,extra=f'stroke-dasharray="5 3" data-source-fire="D{n}"')
        d.line(pt(x,y),pt(x+w,y+h),LIGHT,.65);d.line(pt(x+w,y),pt(x,y+h),LIGHT,.65)
        d.text(a[0]+w*scale/2,a[1]+h*scale/2-2,'D'+str(n),15,BLUE,anchor='middle',weight=600,role='site-label')
        d.text(a[0]+w*scale/2,a[1]+h*scale/2+17,'10 × 20m',13,BLUE,anchor='middle',role='site-label')
    d.close()
    for b in site['buildings']:
        components(d,b,pt,scale)
        xs=[q[0] for q in b['poly']];ys=[q[1] for q in b['poly']];a=pt((min(xs)+max(xs))/2,max(ys)-12)
        d.text(a[0],a[1],b['id']+'号楼',17,INK,anchor='middle',weight=600,role='site-label')
    d.group('facilities')
    for f in site['facilities']:
        x,y,w,h=f['box'];a=pt(x,y)
        if f['type']!='label-only':d.rect(*a,w*scale,h*scale,'#e9edef' if f['type']=='building' else '#edf3e8',GREY,.75,extra=f'data-source-facility="{f["id"]}"'+(' rx="18"' if f['id']=='F03' else ''))
        d.text(a[0]+w*scale/2,a[1]+h*scale/2+5,f['id'],13,INK,anchor='middle',role='site-label')
        if f['id']=='F01':d.line(pt(x,y+55),pt(x+w,y+55),GREY,.7)
    d.close();d.group('entries')
    for e in site['entries']:
        a=pt(*e['point']);dx,dy=(-18,0) if e['id']=='EE' else (0,18 if e['id']=='EN' else -18)
        d.line((a[0]-dx,a[1]-dy),(a[0]+dx,a[1]+dy),AMBER,2,extra=f'data-source-entry="{e["id"]}"')
        if dx:d.poly([(a[0]+dx,a[1]),(a[0]+dx+8,a[1]-5),(a[0]+dx+8,a[1]+5)],AMBER,'none')
        else:d.poly([(a[0],a[1]+dy),(a[0]-5,a[1]+dy-(8 if dy>0 else -8)),(a[0]+5,a[1]+dy-(8 if dy>0 else -8))],AMBER,'none')
        d.text(a[0]+(32 if dx else 0),a[1]+(5 if dx else -27 if dy>0 else 35),e['id'],13,AMBER,anchor='middle',role='site-label')
    d.close()
    d.text(540,188,'北侧道路',18,GREY,anchor='middle',role='road-label');d.text(565,925,'创智街',21,INK,anchor='middle',role='road-label')
    d.text(944,555,'诚\n业\n南\n路',20,INK,anchor='middle',role='road-label');d.text(164,550,'西\n侧\n公\n租\n房',16,GREY,anchor='middle',role='road-label')
    d.text(1070,240,'N',20,INK,anchor='middle');d.line((1046,311),(1069,255),INK,1.7);d.poly([(1069,255),(1057,267),(1072,274)],INK,'none');d.text(1012,345,'G01指北',13,GREY)
    d.text(1000,790,'图示线位',14,GREY);d.text(1000,817,'不按图量取',14,GREY)
    if kind=='S01':
        d.notes([('楼号与图面',['东北1号：用户确认，靠诚业南路。','西北2 / 西南3 / 东南4：配准暂定。','主楼重线；低层配套浅灰。']),('本轮原图复核',['逐栋保留凹凸、楼外疏散梯和附属低层空间。','北侧15个地面车位、两处地下室坡道按原图位置转绘。','道路采用原图可辨边线；不再使用通用环路。']),('资料与精度',['工程号见S03，不能直接当作最终门牌。','全部住宅主楼24层；低层配套单列，不能并称24层。','G01为栅格原图，线位转录近似；面积只读原图注值。'])])
    else:
        d.notes([('交通 / 消防',['EN 北侧车行出入口','ES 南侧车行出入口','EE 东侧人行主出入口','P1 地面车位15个，其中访客9个。','R1 / R2 地下室坡道；D1—D4消防登高场地，原注10×20m。']),('公共配套',['F01 开闭所 / 公变配电','F02 配电房 / 公变配电','F03 物业、健身、消控及社区服务 2层','F04 集中绿地601㎡','F05 体育健身225㎡','F06 室外文化活动100㎡','F07 幼儿活动60㎡','F08 社区文化活动300㎡'])],size=15)
    d.sources([('G01',1),('BN01',None),('NUM-01',None)]);return d.end()

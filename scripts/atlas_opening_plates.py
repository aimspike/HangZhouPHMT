"""Readable exterior opening projections with a matching plan key."""
import json,math
from atlas_drafting import segment,INK,GREY,LIGHT,BLUE,AMBER
from atlas_wall_geometry import wall_regions,wall_rectangles

def opening_records(root,p):
    review=json.loads((root/'references/phmt/plan-review-20261201/review-data.json').read_text(encoding='utf8'))['plans']['ABC'.index(p['id'])]
    amap={'kitchen-north':('A-W01','厨房北窗','north'),'study-north':('A-W02','书房北窗','north'),'living-north':('A-W03','客厅北小窗','north'),'study-west':('A-X01','书房侧窗 / 模型','west'),'master-south':('A-W06','主卧南窗','south')}
    out=[]
    for w in p['layout']['walls']:
        for o in w.get('openings',[]):
            if o['kind'] not in ['window','sliding']:continue
            if p['id']=='A' and w['id']=='west':
                id,name,side=('A-W04','客厅变更侧窗','west') if o.get('scheme') else ('A-W05','卫生间侧窗','west')
            elif p['id']=='A' and o['kind']=='window':id,name,side=amap[w['id']]
            elif o['kind']=='window':
                q=next(q for q in review['windows'] if q['id']==o['sourceId']);id,name,side=q['id'],q['name'],q['side']
            else:id,name,side=p['id']+'-SD01','生活阳台门','south'
            a,b=segment(w,o['a'],o['b']);out.append(dict(id=id,name=name,side=side,a=a,b=b,width=o['b']-o['a'],kind=o['kind'],wall=w['id'],opening=o,changed=bool(o.get('scheme'))))
    e=next(q for q in p['layout']['doors'] if q.get('entry'));hor=e['axis']=='x';a=[e['start'],e['fixed']] if hor else [e['fixed'],e['start']];b=[e['end'],e['fixed']] if hor else [e['fixed'],e['end']]
    out.append(dict(id=p['id']+'-D01',name='入户门',side='east' if p['id']=='A' else 'north',a=a,b=b,width=e['end']-e['start'],kind='entry',changed=False,opening={}))
    return out

def draw_openings(self,p):
    d=self.plate(p['title']+' · 四向门窗投影与平面索引',p['id']+'-ELEV','外侧正视  /  同向退台墙投影合并  /  窗宽约值来自当前平面，普通窗竖向待正式窗表')
    c=p['config'];ox,oz=c['offset'];ww,hh=c['width'],c['depth'];records=opening_records(self.root,p);mpp=485/max(ww,hh);vpp=38
    names={'north':'北','south':'南','west':'西','east':'东'}
    for i,side in enumerate(['north','south','west','east']):
        bx=65+i%2*565;by=215+i//2*355;span=ww if side in ['north','south'] else hh;width=span*mpp;left=bx+(500-width)/2;ground=by+190;top=ground-3*vpp
        d.caption(bx,by,f'{i+1:02}  {names[side]}向外侧正视','同侧不同退台深度已合并投影；地面作图示基线')
        d.group('elevation-'+side)
        d.rect(left,top,width,3*vpp,'#f4f3ee','none',0,extra=f'data-elevation-wall="{side}"')
        d.line((left,top),(left+width,top),GREY,.75,'6 4');d.line((left,ground),(left+width,ground),INK,1.5)
        for x in [left,left+width]:
            d.line((x,top),(x,ground),GREY,.9)
            d.path(f'M{x-4},{top+10}l8,5l-8,5l8,5',stroke=GREY,width=.8)
        items=[r for r in records if r['side']==side]
        labels=[]
        for n,r in enumerate(sorted(items,key=lambda r:min(q[0 if side in ['north','south'] else 1] for q in [r['a'],r['b']]))):
            hor=side in ['north','south'];origin=ox if hor else oz;lo,hi=sorted([q[0 if hor else 1]-origin for q in [r['a'],r['b']]])
            if side in ['north','east']:lo,hi=span-hi,span-lo
            x=left+lo*mpp;w=(hi-lo)*mpp;changed=r['changed'];door=r['kind'] in ['entry','sliding'];color=INK if door else AMBER if changed else BLUE
            bottom=ground if changed or door else ground-.9*vpp;upper=ground-(2.2 if changed or door else 2.3)*vpp
            tag=(f'data-window-elevation="{r["id"]}"' if r['kind']=='window' else 'data-entry-elevation="true"' if r['kind']=='entry' else f'data-balcony-door="{r["id"]}"')
            d.rect(x,upper,w,bottom-upper,'#fff' if door else '#e5f0f4',color,1.3,extra=f'{tag} data-opening-id="{r["id"]}" data-side="{side}" data-width-m="{r["width"]:.6f}"',protect=True)
            if r['kind']=='window' and not changed:
                for y in [upper,bottom]:d.line((x,y),(x+w,y),'white',2);d.line((x,y),(x+w,y),BLUE,1,'3 2')
                # A break mark makes an unknown vertical span visibly symbolic.
                for xx in [x,x+w]:d.path(f'M{xx-3},{(upper+bottom)/2-4}l6,4l-6,4',stroke=BLUE,width=.9)
            if changed:
                for v in r['opening'].get('mullions',[])[1:-1]:d.line((x+w*v,upper),(x+w*v,bottom),color,1)
                for t in r['opening'].get('transoms',[]):d.line((x+w*t['from'],ground-t['height']*vpp),(x+w*t['to'],ground-t['height']*vpp),color,1)
                if r['opening'].get('lining'):d.rect(x,ground-.9*vpp,w,.9*vpp,'#e9e3d8',AMBER,.8,extra='data-lining-mm="900"');d.hatch([(x,ground-.9*vpp),(x+w,ground-.9*vpp),(x+w,ground),(x,ground)],'#a48454')
            if r['kind']=='entry':
                d.line((x+3,upper+3),(x+w-3,upper+3),GREY,.7);d.rect(x+w*.73,ground-.92*vpp,2,4,INK,'none')
            if r['kind']=='sliding':
                d.line((x+w/2,upper),(x+w/2,ground),GREY,1);d.line((x+3,ground-.65*vpp),(x+w/2-3,ground-.65*vpp),GREY,.7)
            label=x+w/2;ly=top-13
            # Keep IDs clear even when narrow windows sit beside each other.
            if any(abs(label-xx)<48 for xx in labels):ly-=20
            labels.append(label);d.text(label,ly,r['id'],15,color,anchor='middle',weight=600,role='opening-id')
            d.line((label,ly+5),(label,upper-4),color,.65)
            dimy=ground+23+(n%2)*22;d.line((x,dimy),(x+w,dimy),GREY,.65)
            for xx in [x,x+w]:d.line((xx,ground+4),(xx,dimy+3),LIGHT,.65);d.line((xx-2,dimy+3),(xx+2,dimy-3),GREY,.8)
            d.text(label,dimy+17,'≈'+str(round(r['width']*1000)),14,GREY,anchor='middle',role='opening-width')
        if not items:d.text(bx+250,ground+47,'本向无已录入的外窗或入户门洞',14,GREY,anchor='middle',role='caption')
        d.text(bx,by+292,'宽度单位mm；约值不能用于门窗下单。',13,GREY,role='caption')
        d.close()
    # Plan key: all markers originate from the same a/b coordinates as the views.
    d.text(1220,205,'平面对应索引',20,INK,weight=600);d.text(1220,234,'与'+p['id']+'-W同向；镜像时东西互换。',14,GREY)
    scale=min(210/ww,260/hh);left=1380-ww*scale/2;top=268
    def pt(x,z):return left+(x-ox)*scale,top+(z-oz)*scale
    d.group('opening-plan-key')
    for kind,rings in wall_regions(p['layout']).items():
        commands=' '.join('M'+' L'.join(f'{x:.3f},{y:.3f}' for x,y in map(lambda q:pt(*q),ring))+' Z' for ring in rings)
        d.path(commands,INK if kind=='wall' else '#b7c3c8','none',0)
    obstacles=[]
    for r in wall_rectangles(p['layout']):
        a,b=pt(r['box'][0],r['box'][1]),pt(r['box'][2],r['box'][3]);obstacles.append([a[0]-3,a[1]-3,b[0]+3,b[1]+3])
        d.rect(a[0],a[1],b[0]-a[0],b[1]-a[1],'none','none',0,extra='data-inset-wall="true"')
    labels=[]
    for r in records:
        a,b=pt(*r['a']),pt(*r['b']);mid=((a[0]+b[0])/2,(a[1]+b[1])/2);color=AMBER if r['changed'] else BLUE if r['kind']=='window' else INK
        d.line(a,b,color,2.4,extra=f'data-plan-opening="{r["id"]}"')
        short='X1' if '-X' in r['id'] else 'D' if r['kind']=='entry' else 'SD' if r['kind']=='sliding' else r['id'][-2:]
        candidates=[(mid[0]+dx,mid[1]+dy) for dy in [-18,18,-34,34,-50,50,0] for dx in [0,-20,20,-36,36]]
        def clear(q):
            x,y=q;box=[x-11,y-7,x+11,y+9]
            return 1230<box[0] and box[2]<1545 and 253<box[1] and box[3]<550 and all(box[2]<v[0] or box[0]>v[2] or box[3]<v[1] or box[1]>v[3] for v in obstacles+labels)
        q=next((q for q in candidates if clear(q)),None);assert q,(p['id'],r['id'],'plan key label')
        labels.append([q[0]-11,q[1]-7,q[0]+11,q[1]+9]);d.line(mid,q,LIGHT,.7)
        d.text(q[0],q[1]+5,short,13,color,anchor='middle',weight=600,role='opening-key',extra=f'data-key-for="{r["id"]}"')
    d.close();d.text(1380,top-12,'01 北',13,GREY,anchor='middle');d.text(1380,top+hh*scale+23,'02 南',13,GREY,anchor='middle')
    d.text(1235,385,'03\n西',12,GREY,anchor='middle');d.text(1534,385,'04\n东',12,GREY,anchor='middle')
    d.text(1220,590,'编号 / 开口名称',16,INK,weight=600)
    for i,r in enumerate(sorted(records,key=lambda r:r['id'])):
        yy=622+i*25;label=r['name'].replace('（原复核图漏项）','').replace('（兼夹间）','')
        # Short, readable room names; the source and construction limitation are
        # carried by the shared notes, not squeezed into the plan key.
        if len(label)>12:label=label[:12]
        d.text(1220,yy,r['id'],14,AMBER if r['changed'] else BLUE if r['kind']=='window' else INK)
        d.text(1292,yy,label,15,GREY)
    d.text(1220,885,'蓝：普通窗，虚线端表示窗高待核。',13,GREY);d.text(1220,910,'赭：变更窗；灰填：900mm内衬。',13,GREY)
    d.text(1220,935,'图向未与具体门牌朝向核准。',12,GREY)
    d.text(65,932,'外窗与入户门为交付核对项；阳台门另标SD。开启扇、玻璃性能、安装节点及责任仍需门窗表和合同。',14,GREY)
    d.sources([('W01',p['page']),('M-'+p['id'],None)]);return d.end()

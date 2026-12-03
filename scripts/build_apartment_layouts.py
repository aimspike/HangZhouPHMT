"""Orthogonal B/C layouts from the reviewed W01 plan; dimensions in metres.

Dimension-chain anchors calibrate the drawing. Unlabelled openings and wall
thicknesses remain estimates, never structural/measurement assertions.
"""
from pathlib import Path
import json,hashlib,bisect
from apartment_door_parking import apply as apply_door_parking
ROOT=Path(__file__).resolve().parents[1]
review=ROOT/'references/phmt/plan-review-20261201/review-data.json'
plans=json.loads(review.read_text(encoding='utf-8'))['plans']
def dump(p,data):
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def generate(key):
    p=next(p for p in plans if p['id']==key);w,d=[v/1000 for v in p['size']];ox,oz=(6.2-w)/2,(12.5-d)/2
    if key=='B':
        xx=[(161,0),(245,1.5),(358,3.5),(400,4.3),(460,5.3),(520,6.4),(595,7.7),(618,8.1),(702,9.6)]
        zz=[(154,0),(239,1.5),(293,2.45),(353,3.5),(356,3.5),(422,4.8),(555,7.1),(600,7.9),(640,8.6)]
        outline=[[0,0],[4.3,0],[4.3,1.5],[8.1,1.5],[8.1,3.5],[9.6,3.5],[9.6,8.6],[0,8.6]]
        rooms=[['hall','玄关',0,0,1.5,2.45],['kitchen','厨房',1.5,0,2,2.45],['equipment2','设备平台',3.5,0,.8,1.5],['bath','卫生间',3.5,1.5,1.8,2],['study','书房',5.3,1.5,2.8,2],['dining','餐厅',0,2.45,3.5,1.85],['living','客厅',0,4.3,3.5,2.8],['corridor','过道',3.5,3.5,4.2,1.3],['storage','储藏间',7.7,3.5,1.9,1.3],['second','次卧',3.5,4.8,2.9,3.1],['master','主卧',6.4,4.8,3.2,3.8],['balcony','生活阳台',0,7.1,3.5,1.5],['equipment1','设备平台',3.5,7.9,2.9,.7]]
        extra=[[[358,154],[358,239]],[[460,356],[618,356]],[[520,422],[595,422]]]
        ids=['entry','kitchen','bath','study','storage','second','master','balcony']
    else:
        xx=[(140,0),(225,1.5),(244,1.8),(284,2.6),(310,3.2),(403,4.6),(484,6.1)]
        zz=[(150,0),(215,1.15),(296,2.6),(469,5.7),(624,8.4),(670,9.2),(708,9.9)]
        outline=[[1.8,0],[6.1,0],[6.1,9.9],[0,9.9],[0,2.6],[2.6,2.6],[2.6,1.15],[1.8,1.15]]
        rooms=[['equipment2','设备平台',1.8,0,.8,1.15],['kitchen','厨房',2.6,0,2,2.6],['hall','玄关',4.6,0,1.5,2.6],['bath','卫生间',0,2.6,1.5,3.1],['dining','餐厅',1.5,2.6,1.1,3.1],['living','客厅',2.6,2.6,3.5,3.1],['master','主卧',0,5.7,3.2,3.5],['second','次卧',3.2,5.7,2.9,2.7],['balcony','生活阳台',3.2,8.4,2.9,1.5],['equipment1','设备平台',0,9.2,3.2,.7]]
        extra=[];ids=['entry','kitchen','bath','master','second','balcony']
    def interp(v,anchors):
        i=max(0,min(len(anchors)-2,bisect.bisect_right([a[0] for a in anchors],v)-1));a,b=anchors[i:i+2];return a[1]+(v-a[0])/(b[0]-a[0])*(b[1]-a[1])
    def coord(pt):return [round(interp(pt[0],xx)+ox,6),round(interp(pt[1],zz)+oz,6)]
    # Split long source polylines at guard boundaries before assigning openings.
    raw=[]
    for chain in p['walls']+extra:
        for a,b in zip(chain,chain[1:]):
            axis=0 if a[1]==b[1] else 1;fixed=1-axis;lo,hi=sorted([a[axis],b[axis]]);cuts={lo,hi}
            for g,h in p['guards']:
                if g[fixed]==h[fixed]==a[fixed]:cuts.update(v for v in [g[axis],h[axis]] if lo<v<hi)
            cuts=sorted(cuts)
            for l,r in zip(cuts,cuts[1:]):
                aa=list(a);bb=list(b);aa[axis]=l;bb[axis]=r
                guard=any(g[fixed]==h[fixed]==a[fixed] and min(g[axis],h[axis])<=l and max(g[axis],h[axis])>=r for g,h in p['guards'])
                entry=(tuple(aa),tuple(bb),guard)
                if entry not in raw:raw.append(entry)
    # Union collinear source strokes. The bathroom north wall and the exterior
    # polyline partly describe the same segment; duplicating it causes z-fighting.
    grouped={}
    for aa,bb,guard in raw:
        axis=0 if aa[1]==bb[1] else 1;fixed=1-axis
        grouped.setdefault((axis,aa[fixed],guard),[]).append((aa[axis],bb[axis]))
    raw=[]
    for (axis,fixed,guard),intervals in grouped.items():
        merged=[]
        for lo,hi in sorted(intervals):
            if merged and lo<=merged[-1][1]:merged[-1][1]=max(merged[-1][1],hi)
            else:merged.append([lo,hi])
        for lo,hi in merged:
            a=[fixed,fixed];b=[fixed,fixed];a[axis]=lo;b[axis]=hi;raw.append((a,b,guard))
    walls=[]
    for i,(aa,bb,guard) in enumerate(raw):
        a,b=coord(aa),coord(bb)
        if a==b:continue
        # W01 p9: the master-bedroom side of the south equipment platform is
        # a solid exterior wall. Keep the source segment/id and open platform
        # perimeter, correcting only the reviewed guard classification.
        if key=='B' and a==[round(6.4+ox,6),round(7.9+oz,6)] and b==[round(6.4+ox,6),round(8.6+oz,6)]:guard=False
        wall={'id':f'{key.lower()}-wall-{i:02d}','a':a,'b':b,'t':.08 if guard else .17,'height':.95 if guard else 2.96}
        if guard:wall['guard']=True
        walls.append(wall)
    doors=[]
    for op in p['windows']+p['doors']:
        a,b=coord(op['a']),coord(op['b']);axis=0 if a[1]==b[1] else 1;fixed=1-axis
        target=next((v for v in walls if abs(v['a'][fixed]-a[fixed])<1e-5 and abs(v['b'][fixed]-a[fixed])<1e-5 and v['a'][axis]<=a[axis]+1e-5 and v['b'][axis]>=b[axis]-1e-5),None)
        if target is None:raise ValueError(f'Opening without wall: {op["id"]}')
        opening={'a':round(a[axis]-target['a'][axis],6),'b':round(b[axis]-target['a'][axis],6),'kind':'window' if 'changed' in op else 'sliding' if op['kind']=='balcony' else 'door','sourceId':op['id']}
        if op.get('changed'):
            opening.update(id=op['id'],scheme='floor-to-ceiling-2025',bottom=-.0235,top=2.2,exteriorSide=1,frameDepth=.05,mullions=[0,.3333333333333333,1],transoms=[{'height':.9,'from':0,'to':.3333333333333333}],lining={'height':.9,'thickness':.08},note='W01原方案保留900mm内衬墙；未采用未来封窗。窗顶及节点为比例估算。')
            if key=='C':opening.update(mullions=[0,.5,1],transoms=[],facadePattern='two-full-height-panes')
        if 'changed' not in op and op['kind']!='balcony':
            idx=p['doors'].index(op);id=ids[idx];opening['door']=id
            # A north/south doorway rotates around x; z doors rotate around y.
            config={'id':id,'name':op['name'],'axis':'x' if axis==0 else 'z','fixed':a[fixed],'start':a[axis],'end':b[axis],'depth':target['t'],'hingeSide':'right','angle':1.5707963267948966}
            if id=='entry':config['entry']=True
            if key=='C' and id=='master':
                config['end']=round(3.2+ox-.115,6);opening['b']=round(config['end']-target['a'][axis],6)
            if id=='study':config['hingeSide']='left'
            if id in ['master','second']:
                config['hingeSide']='right' if id=='master' else 'left';config['angle']=1.5707963267948966 if id=='master' else -1.5707963267948966
            if id=='kitchen':config['angle']=1.5707963267948966 if key=='B' else -1.5707963267948966
            if id=='bath':config['hingeSide']='right';config['angle']=1.5707963267948966
            if id=='storage':config['angle']=-1.5707963267948966
            if key=='C' and id=='kitchen':config['hingeSide']='right';config['angle']=1.5707963267948966
            if id!='entry':config['sideWall']=config['end'] if config['hingeSide']=='right' else config['start']
            doors.append(config)
        target.setdefault('openings',[]).append(opening)
    apply_door_parking(key.lower(),doors)
    # Transcribe visible black patches only, without declaring bearing capacity.
    bearing=[]
    for group in p.get('black_groups',[]):
        for rect in group['rects']:
            x,y,x2,y2=rect;aa=coord([x,y]);bb=coord([x2,y2]);along=(x2-x)>=(y2-y)
            bearing.append({'a':[aa[0],(aa[1]+bb[1])/2] if along else [(aa[0]+bb[0])/2,aa[1]],'b':[bb[0],(aa[1]+bb[1])/2] if along else [(aa[0]+bb[0])/2,bb[1]],'t':abs(bb[1]-aa[1]) if along else abs(bb[0]-aa[0]),'confirmedBearing':False})
    layout={'version':1,'family':key.lower(),'units':'metres','defaultDoorType':'hinged','source':'references/phmt/window-change-2025/files/W01-facade-window-optimization-20250825.pdf','sourcePage':9 if key=='B' else 10,'note':'外侧尺寸链校准；未标注墙厚/洞口/窗高为图面估算。实黑转录不确认承重；不是施工图。','windowScheme':{'id':'external-window-2025','type':'89-B' if key=='B' else '65-C','platformEnclosures':False,'liningRetained':True},'walls':walls,'doors':doors,'bearing':bearing}
    config={'id':key.lower(),'label':'89-B' if key=='B' else '65-C','width':w,'depth':d,'offset':[ox,oz],'slab':[[round(x+ox,6),round(z+oz,6)] for x,z in outline],'rooms':[{'id':i,'name':n,'x':round(x+ox,6),'z':round(z+oz,6),'w':ww,'d':dd} for i,n,x,z,ww,dd in rooms],'sourceReviewSha256':hashlib.sha256(review.read_bytes()).hexdigest(),'accuracy':layout['note']}
    # The roof follows the apartment perimeter with 180 mm overlaps; platforms
    # stay open. Polygon built from a union of room rectangles, in metre units.
    rectangles=[(round(r['x']-.18,6),round(r['z']-.18,6),round(r['x']+r['w']+.18,6),round(r['z']+r['d']+.18,6)) for r in config['rooms'] if not r['id'].startswith('equipment')]
    xs=sorted({v for a,b,c,d in rectangles for v in [a,c]});zs=sorted({v for a,b,c,d in rectangles for v in [b,d]});edges={}
    for x,xx in zip(xs,xs[1:]):
        for z,zz in zip(zs,zs[1:]):
            if not any(a<(x+xx)/2<c and b<(z+zz)/2<d for a,b,c,d in rectangles):continue
            corners=[(x,z),(xx,z),(xx,zz),(x,zz)]
            for a,b in zip(corners,corners[1:]+corners[:1]):
                if (b,a) in edges:del edges[b,a]
                else:edges[a,b]=True
    links={a:b for a,b in edges};first=min(links);loop=[first];v=links[first]
    while v!=first:loop.append(v);v=links[v]
    config['roof']=[list(b) for a,b,c in zip(loop[-1:]+loop[:-1],loop,loop[1:]+loop[:1]) if not (a[0]==b[0]==c[0] or a[1]==b[1]==c[1])]
    views=({'living':[2.6,4.7,.5,5.7],'dining':[1.1,4.1,2.1,3.4],'kitchen':[2.1,1.9,3.1,1.0],'bath':[4.8,2.8,3.9,1.9],'study':[7.5,3,6,2],'storage':[8.0,4.15,9.3,4.15],'master':[8.0,5.8,8.5,6.8],'second':[5.85,7.4,4.4,6.5],'balcony':[2.1,7.8,.45,8.0],'corridor':[4.7,4.15,4,4.15],'hall':[.30,1.0,.30,3]} if key=='B' else {'living':[4.6,3.8,1.7,3.5],'dining':[2.5,4.2,2.65,3.35],'kitchen':[3.75,1.5,2.9,1.2],'master':[2.6,6.6,1,7.9],'second':[5.65,7.8,4.3,7.4],'bath':[1.0,4.6,.4,4.9],'balcony':[4.4,9.1,5.6,9.2],'hall':[5.35,2.15,5.35,3.5]})
    config['views']={id:[round(v[0]+ox,6),round(v[1]+oz,6),round(v[2]+ox,6),round(v[3]+oz,6)] for id,v in views.items()}
    dump(ROOT/f'src/apartments/{key.lower()}/plan-layout.json',layout);dump(ROOT/f'src/apartments/{key.lower()}/apartment.json',config)
    print(key,len(walls),'walls',len(doors),'doors',len(config['rooms']),'rooms')
for key in ['B','C']:generate(key)


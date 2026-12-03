"""Export dimensioned apartment linework to neutral, editable millimetre DXF.

Site tracing has image-pixel coordinates, so it deliberately has no metric DXF.
"""
from pathlib import Path
import hashlib,json,math,sys
from atlas_drafting import segment
from atlas_wall_geometry import wall_regions,wall_rectangles

def export_cad(root,lib,plans,site):
    try:import ezdxf
    except ImportError:
        sys.path.insert(0,str(root/'work/atlas-professional/python-packages'));import ezdxf
    from ezdxf.enums import TextEntityAlignment
    target=lib/'cad';target.mkdir(exist_ok=True);records=[]
    layers={'WALL':(7,35),'WINDOW':(4,18),'CHANGE_WINDOW':(30,25),'SOURCE_BLACK_UNCONFIRMED':(1,25),'DOOR_OPENING':(8,13),'DOOR_LEAF_MODEL':(8,13),'OPEN_PLATFORM':(8,13),'DIMENSION_SOURCE':(8,13),'ROOM':(7,18),'NOTES':(8,13)}
    for p in plans:
        for mirror in [False,True]:
            code=p['id']+('-E' if mirror else '-W');doc=ezdxf.new('R2010');doc.units=4;doc.header['$MEASUREMENT']=1
            # Deterministic metadata and entity handles keep repeated builds stable.
            doc.header['$TDCREATE']=2461376.;doc.header['$TDUPDATE']=2461376.;doc.header['$FINGERPRINTGUID']='{00000000-0000-0000-0000-000000000002}';doc.header['$VERSIONGUID']='{00000000-0000-0000-0000-000000000002}'
            doc.styles.new('PHMT-CJK',dxfattribs={'font':'msyh.ttc'})
            for name,(color,weight) in layers.items():doc.layers.new(name,dxfattribs={'color':color,'lineweight':weight})
            m=doc.modelspace();c=p['config'];ox,oz=c['offset'];width,depth=c['width'],c['depth']
            def pt(x,z):return ((width-(x-ox) if mirror else x-ox)*1000,-(z-oz)*1000)
            def line(a,b,layer):return m.add_line(a,b,dxfattribs={'layer':layer})
            def text(x,y,value,size,layer='NOTES',align=TextEntityAlignment.LEFT):return m.add_text(value,dxfattribs={'height':size,'style':'PHMT-CJK','layer':layer}).set_placement((x,y),align=align)
            walls=windows=0
            regions=wall_regions(p['layout'])
            for kind,rings in regions.items():
                for ring in rings:
                    m.add_lwpolyline([pt(*q) for q in ring],close=True,dxfattribs={'layer':'OPEN_PLATFORM' if kind=='guard' else 'WALL'});walls+=1
            for w in p['layout']['walls']:
                for o in w.get('openings',[]):
                    a,b=segment(w,o['a'],o['b']);layer='CHANGE_WINDOW' if o.get('scheme') else 'WINDOW'
                    if o['kind'] in ['window','sliding']:
                        dx,dz=b[0]-a[0],b[1]-a[1];length=math.hypot(dx,dz);nx,nz=-dz/length,dx/length
                        for off in [-w['t']/2,0,w['t']/2]:line(pt(a[0]+nx*off,a[1]+nz*off),pt(b[0]+nx*off,b[1]+nz*off),layer)
                        if o.get('lining'):line(pt(a[0]+nx*.08,a[1]+nz*.08),pt(b[0]+nx*.08,b[1]+nz*.08),'CHANGE_WINDOW')
                        windows+=1
            for b in p['layout']['bearing']:line(pt(*b['a']),pt(*b['b']),'SOURCE_BLACK_UNCONFIRMED')
            for door in p['layout']['doors']:
                horizontal=door['axis']=='x';a=(door['start'],door['fixed']) if horizontal else (door['fixed'],door['start']);b=(door['end'],door['fixed']) if horizontal else (door['fixed'],door['end'])
                if door.get('defaultType')=='sliding':
                    line(pt(*a),pt(*b),'DOOR_OPENING');panel=(door['end']-door['start']-.056)/2+.02;park=door['end']+.04
                    for i in range(2):
                        normal=door.get('outside',1)*(door['depth']/2+.076+i*.035);x,z=(park,door['fixed']+normal) if horizontal else (door['fixed']-normal,park);end=(x+panel,z) if horizontal else (x,z+panel);line(pt(x,z),pt(*end),'DOOR_LEAF_MODEL')
                    continue
                line(pt(*a),pt(*b),'DOOR_OPENING');hinge=a if door['hingeSide']=='left' else b;free=b if door['hingeSide']=='left' else a;v=(free[0]-hinge[0],free[1]-hinge[1]);co,si=math.cos(door['angle']),math.sin(door['angle']);end=(hinge[0]+v[0]*co+v[1]*si,hinge[1]-v[0]*si+v[1]*co);line(pt(*hinge),pt(*end),'DOOR_LEAF_MODEL')
            for r in c['rooms']:
                x,y=pt(r['x']+r['w']/2,r['z']+r['d']/2);text(x,y,r['name'],140 if r['w']<1.6 else 180,'ROOM',TextEntityAlignment.MIDDLE_CENTER)
            # Source dimension chains use external origin/extent, independently
            # of the approximate traced internal wall centre lines.
            for side,values in p['dims'].items():
                pos=0;horizontal=side in ['north','south'];sign=-1 if side in ['north','west'] else 1
                if not horizontal and mirror:sign*=-1
                for val in values:
                    a=pt(ox+pos/1000 if horizontal else ox+(0 if side=='west' else width),oz+(0 if side=='north' else depth) if horizontal else oz+pos/1000)
                    b=pt(ox+(pos+val)/1000 if horizontal else ox+(0 if side=='west' else width),oz+(0 if side=='north' else depth) if horizontal else oz+(pos+val)/1000)
                    if horizontal:
                        y=600 if side=='north' else -depth*1000-600;aa=(a[0],y);bb=(b[0],y);text((a[0]+b[0])/2,y+100+(200 if val<500 else 0),str(val),140,'DIMENSION_SOURCE',TextEntityAlignment.CENTER)
                    else:
                        x=-750 if sign<0 else width*1000+750;aa=(x,a[1]);bb=(x,b[1]);text(x+sign*120,(a[1]+b[1])/2,str(val),140,'DIMENSION_SOURCE',TextEntityAlignment.MIDDLE_RIGHT if sign<0 else TextEntityAlignment.MIDDLE_LEFT)
                    line(aa,bb,'DIMENSION_SOURCE')
                    for q,v in [(a,aa),(b,bb)]:line(q,v,'DIMENSION_SOURCE');line((v[0]-50,v[1]-70),(v[0]+50,v[1]+70),'DIMENSION_SOURCE')
                    pos+=val
            x=width*1000+2600
            for i,value in enumerate([code+'  璞荟铭庭当前建筑整理','单位 mm；基于项目近似墙线。','外侧尺寸链来源 W01 p'+str(p['page']),'SOURCE_BLACK_UNCONFIRMED 只转录实黑。','承重待正式结构图；不能据此拆改。','DOOR_LEAF_MODEL 为当前模型开启示意。','平台及生活阳台不增封窗。','原始出处见同包图签短链接。']):text(x,-i*420,value,180)
            doc.set_modelspace_vport(height=depth*1000+2500,center=(width*1000/2,-depth*1000/2));auditor=doc.audit();assert not auditor.errors
            path=target/(code+'.dxf');doc.saveas(path)
            # Keep the catalog/archive hashes stable across Windows and GitHub.
            path.write_bytes(path.read_bytes().replace(b'\r\n',b'\n'))
            reopened=ezdxf.readfile(path);assert reopened.units==4 and not reopened.audit().errors
            records.append(dict(id=code,path='cad/'+path.name,units='mm',family=p['id'],mirror=mirror,source=p['modelSource'],sourceSha256=p['modelSha256'],walls=walls,wallMethod='orthogonal boolean union with existing shared junction infills; no opening buffer',junctionFills=sum('junction' in r for r in wall_rectangles(p['layout'])),windows=windows,doors=len(p['layout']['doors']),blackMarks=len(p['layout']['bearing']),entities=len(reopened.modelspace()),layers=list(layers),sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    (lib/'cad-provenance.json').write_text(json.dumps({'format':'AutoCAD DXF R2010 / millimetres','files':records,'siteExcluded':'G01 polygon transcription is in rectified image pixels, not survey metres. No falsely metric site CAD is exported.','notes':'SVG is the checked presentation master. DXF geometry is editable source linework; font substitution may vary by CAD application.'},ensure_ascii=False,indent=2)+'\n',encoding='utf8')

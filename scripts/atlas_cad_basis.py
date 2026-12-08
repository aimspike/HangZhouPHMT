"""Adopt the reviewed CAD plates without reconstructing their wall geometry.

The runtime layouts are deliberately not inputs. Vertical opening dimensions
are absent from CAD-01: the elevation bands only locate planar symbols.
"""
from pathlib import Path
import copy, hashlib, json
import xml.etree.ElementTree as ET
import ezdxf
from ezdxf import bbox, xclip
from ezdxf.math import Vec3
from atlas_drafting import Plate, INK, GREY, BLUE, LIGHT

NAME = 'standard-floor-cad-20261207'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class CadBasis:
    def __init__(self, root, lib, url):
        self.root, self.lib, self.url = root, lib, url
        self.source = root / 'references/phmt' / NAME
        self.data = json.loads((self.source / 'drawing-data.json').read_text(encoding='utf8'))
        self.manifest = json.loads((self.source / 'manifest.json').read_text(encoding='utf8'))
        self.source_dxf = self.source / self.data['source']
        self.doc = ezdxf.readfile(self.source_dxf)
        self.records, self.cad_records, self.openings = [], [], {}

    def adopted_plate(self, original, code):
        """Change the sheet references; retain the exact CAD plot subtree."""
        text = (self.source / f'drawings/{original}.svg').read_text(encoding='utf8')
        text = text.replace(original, code).replace('REVIEW.01', 'REV.06')
        text = text.replace('2026.12.07', '2026.12.08').replace('2026-12-07', '2026-12-08')
        text = text.replace('西侧原块', 'CAD 图左侧').replace('东侧镜像块', 'CAD 图右侧')
        text = text.replace(code+'  /  01', code+'  /  06')
        text = text.replace('标准层 CAD 复核图册', '当前图册 / CAD 基准平面')
        text = text.replace('审核版  /  非竣工认定', 'CAD 基准 / 竣工状态待核')
        text = text.replace('未将2025窗改或用户装修修订写回本CAD。', '窗改与项目修订另见 W-CURRENT。')
        text = text.replace('未替换三维模型与既有烘焙', '仅采用二维图册；三维版本另列')
        text = text.replace('/standard-floor-cad-20261207/s/CAD-01.html', '/current-atlas-20261202/s/CAD-01.html')
        source_plate = next(p for p in self.manifest['drawings'] if p['code'] == original)
        self.records.append(dict(id=code, sourceCode=original,
                                 sourceSvg=f'references/phmt/{NAME}/drawings/{original}.svg',
                                 sourceSvgSha256=sha(self.source / f'drawings/{original}.svg'),
                                 sourcePlacement=source_plate, geometry='unchanged CAD plot subtree'))
        return text

    def plans(self):
        return [dict(id=k, title=t['title'], source='CAD-01', sourceBlock=t['sourceBlock'],
                     sourceBuilding=t['sourceBuilding'], axisExtentMm=next(
                         p['axisExtentMm'] for p in self.manifest['drawings'] if p['code'] == f'U-{k}-W'),
                     sides='W/E denote CAD left/right, not verified geographic orientation or doorplate',
                     runtimeGeometryAdopted=False)
                for k, t in self.data['types'].items()]

    def opening_data(self, family):
        # Each location selects an actual CAD block, not a model opening.
        windows = {
            'A': [('书房窗', 'up', (2950,11900)), ('厨房窗','up',(5250,12600)),
                  ('客厅上侧小窗','up',(950,9700)), ('主卧窗','down',(1700,800)),
                  ('客厅侧窗','left',(100,7950)), ('卫生间窗','left',(100,5750))],
            'B': [('书房窗','up',(2900,7200)), ('厨房侧窗','left',(6200,7700)),
                  ('卫生间窗','up',(5450,7200)), ('主卧窗','down',(1700,100)),
                  ('次卧窗','down',(4650,800)), ('过道上侧小窗','up',(850,5200))],
            'C': [('厨房侧窗','left',(2800,8200)), ('卫生间窗','up',(1150,6900)),
                  ('主卧窗','down',(1750,300)), ('客餐厅上侧窗','up',(2250,6900))],
        }
        doors = {'A': [('阳台门','down',(4750,1600)), ('入户门','right',(6300,9000))],
                 'B': [('阳台门','down',(7850,1600)), ('入户门','up',(9000,8700))],
                 'C': [('阳台门','down',(4700,1100)), ('入户门','up',(5600,9500))]}
        block = self.doc.blocks[self.data['types'][family]['sourceBlock']]
        inserts = [e for e in block if e.dxftype() == 'INSERT' and e.dxf.layer == 'A-WIND']
        rows = []
        for kind, values in [('window', windows[family]), ('door', doors[family])]:
            for n, (name, face, loc) in enumerate(values, 1):
                entity = min(inserts, key=lambda e: (Vec3(e.dxf.insert)-Vec3(*loc,0)).magnitude)
                assert (Vec3(entity.dxf.insert)-Vec3(*loc,0)).magnitude < .05
                box = bbox.extents([entity], fast=True)
                axis = 0 if face in ['up','down'] else 1
                lo, hi = box.extmin[axis], box.extmax[axis]
                rows.append(dict(id=f'{family}-'+('W' if kind=='window' else 'D')+f'{n:02}',
                                 name=name, kind=kind, face=face, a=lo, b=hi,
                                 widthMm=round(hi-lo,3), centre=list(entity.dxf.insert)[:2],
                                 sourceHandle=entity.dxf.handle, sourceBlock=entity.dxf.name,
                                 verticalDimensionsKnown=False,
                                 widthBasis='CAD symbol planar span, not certified rough opening or fabrication size'))
        self.openings[family] = rows
        return rows

    def elevations(self, family):
        rows = self.opening_data(family)
        t = self.data['types'][family]
        p = Plate(t['title']+' · CAD 门窗定位与四向核对', family+'-ELEV',
                  '平面跨度直接读 CAD 符号；竖向未给出，以断开定位带表示，不推定窗高 / 窗台 / 分格。', self.url)
        # This plate has a distinct revision from unchanged source/facade plates.
        p.parts = [s.replace('REV.05  ·  2026.12.03','REV.06  ·  2026.12.08')
                   .replace(family+'-ELEV / 05',family+'-ELEV / 06')
                   .replace('2026-12-03','2026-12-08') for s in p.parts]
        maxx=max(v[0] for v in t['footprint']);maxy=max(v[1] for v in t['footprint'])
        minx=min(v[0] for v in t['footprint']);miny=min(v[1] for v in t['footprint'])
        faces=[('up','01 图上侧 · 外侧看入',65,195),('down','02 图下侧 · 外侧看入',630,195),
               ('left','03 图左侧 · 外侧看入',65,555),('right','04 图右侧 · 外侧看入',630,555)]
        for face,title,x,y in faces:
            p.text(x,y,title,22,weight=600)
            p.text(x,y+31,'同侧退台合并定位；横向按 CAD，竖向不按比例。',14,GREY)
            axis=0 if face in ['up','down'] else 1
            low,high=(minx,maxx) if axis==0 else (miny,maxy)
            scale=490/(high-low);yy=y+120
            # Outside looking in: upper and right sides reverse horizontal order.
            def xpos(v):return x+((high-v) if face in ['up','right'] else (v-low))*scale
            p.line((x,yy),(x+490,yy),LIGHT,1,dash='6 5')
            p.line((x,yy+80),(x+490,yy+80),LIGHT,1,dash='6 5')
            p.text(x,yy+117,'仅定位开口 · 窗顶 / 窗台 / 门高均待核',14,GREY)
            current=sorted([r for r in rows if r['face']==face],key=lambda r:min(xpos(r['a']),xpos(r['b'])))
            if not current:p.text(x+245,yy+48,'CAD 未识别此侧外窗 / 外门符号',16,GREY,anchor='middle')
            for r in current:
                xx=min(xpos(r['a']),xpos(r['b']));width=(r['b']-r['a'])*scale
                # Open vertical lines avoid drawing a fictitious top or sill.
                color=BLUE if r['kind']=='window' else INK
                for vx in [xx,xx+width]:
                    p.line((vx,yy-8),(vx,yy+30),color,1.5)
                    p.path(f'M{vx-4},{yy+30}l8,6l-8,6l4,4',stroke=color,width=1.2)
                    p.line((vx,yy+46),(vx,yy+88),color,1.5)
                p.line((xx,yy+101),(xx+width,yy+101),color,.8)
                # Two levels keep adjacent small-window annotations separate.
                index=current.index(r);ty=y+80+(index%2)*24
                p.text(xx+width/2,ty,r['id'],16,color,anchor='middle',weight=600,
                       extra=f'data-cad-opening="{r["id"]}" data-width-mm="{r["widthMm"]}"')
                p.line((xx+width/2,ty+6),(xx+width/2,yy-12),LIGHT,.7)
                p.text(xx+width/2,yy+151+(index%2)*26,f'{r["widthMm"]:g}',15,color,anchor='middle')
            p.text(x,y+325,'跨度单位 mm；不用于采购下单或竖向施工。',14,GREY)
        p.text(1220,195,'CAD-W 平面对应',20,weight=600)
        p.text(1220,225,'图上 / 下 / 左 / 右是图向，不作地理定向。',13,GREY)
        # Use exactly the CAD plan geometry for the index, without tiny room text.
        root=ET.parse(self.source/f'drawings/U-{family}-W.svg').getroot()
        plot=next(e for e in root.iter() if e.attrib.get('data-role')=='plan')
        plot=copy.deepcopy(plot)
        for e in list(plot):
            if e.attrib.get('id') in ['room-labels','source-axis-dimensions']:plot.remove(e)
        plot.set('x','1225');plot.set('y','248');plot.set('width','320');plot.set('height','330')
        p.parts.append(ET.tostring(plot,encoding='unicode'))
        source_plate=next(r for r in self.manifest['drawings'] if r['code']==f'U-{family}-W')
        bounds=source_plate['placement']['sourceBounds'];origin=source_plate['sourceInsert']
        bw,bh=bounds[2]-bounds[0],bounds[3]-bounds[1];scale=min(320/bw,330/bh)
        px,py=1225+(320-bw*scale)/2,248+(330-bh*scale)/2
        for r in rows:
            sx=px+(origin[0]+r['centre'][0]-bounds[0])*scale
            sy=py+(bounds[3]-origin[1]-r['centre'][1])*scale
            dx,dy={'up':(0,13),'down':(0,-13),'left':(13,0),'right':(-13,0)}[r['face']]
            # Short keys sit inside the rooms; leaders touch only the symbol.
            xx,yy=sx+dx,sy+dy
            p.line((sx,sy),(xx,yy),BLUE,.6)
            key=r['id'].split('-')[1]
            p.text(xx,yy+3,key,10,BLUE,anchor='middle',weight=600,role='cad-opening-key')
        p.text(1220,610,'编号 / 名称 / CAD 符号跨度',17,weight=600)
        for i,r in enumerate(rows):p.text(1220,644+i*27,f'{r["id"]}  {r["name"]}  {r["widthMm"]:g}',14,GREY)
        p.text(1220,900,'镜像户型将图左 / 图右整体对换。',13,GREY)
        p.text(65,935,'外窗及入户门为交付核对项；内门开向、供应范围、竖向尺寸与 2025 变更须另查正式门窗表。',15,GREY)
        p.sources([('CAD-01',None),('W01',8+'ABC'.index(family))])
        return p.end()

    def export_cad(self):
        """Keep source floor contexts in blocks and crop with an explicit XCLIP.

        A rectangle intersection cannot faithfully trim hatch/door arcs. XCLIP
        retains source entities and their dependencies; the underlying floor
        context is disclosed in the provenance and file notes.
        """
        data=self.data;inserts=list(self.doc.modelspace().query('INSERT'))
        for source_plate in self.manifest['drawings']:
            original=source_plate['code'];unit=source_plate['kind']=='apartment'
            code=original[2:] if unit else 'ST-'+str(source_plate['sourceNumber'])
            bno=source_plate['sourceBuilding'] if unit else source_plate['sourceNumber']
            building=next(b for b in data['buildings'] if b['number']==bno)
            roots=[]
            for e in self.doc.modelspace():
                box=bbox.extents([e],fast=True)
                if not box.has_data or not building['xRange'][0]<box.center.x<building['xRange'][1]:continue
                if e.dxftype()=='TEXT' or (e.dxftype()=='INSERT' and e.dxf.name=='*U150'):continue
                if e.dxf.layer=='DIM_SYMB' and box.center.y<362000:continue
                roots.append(e)
            # Clone the already public, dependency-clean source document. Move
            # its actual roots into a context block instead of importing them:
            # DIMENSION anonymous blocks and ATTRIB styles must stay intact.
            dest=ezdxf.readfile(self.source_dxf);dest.units=4;dest.header['$MEASUREMENT']=1
            dest.header['$LASTSAVEDBY']='PHMT'
            context=dest.blocks.new('CAD-01-FLOOR-CONTEXT')
            for original_entity in roots:
                dest.modelspace().move_to_layout(dest.entitydb[original_entity.dxf.handle],context)
            dest.modelspace().delete_all_entities()
            if unit:
                target=min((i for i in inserts if i.dxf.name==source_plate['sourceBlock']),key=lambda i:(Vec3(i.dxf.insert)-Vec3(source_plate['sourceInsert'])).magnitude)
                offset=Vec3(target.dxf.insert);ref=dest.modelspace().add_blockref(context.name,-offset)
                from build_standard_floor_atlas import world_mapper
                typ=data['types'][source_plate['family']]
                original_ref=min((i for i in inserts if i.dxf.name==typ['sourceBlock']),key=lambda i:(Vec3(i.dxf.insert)-Vec3(typ['referenceInsert'])).magnitude)
                mapper=world_mapper(original_ref,target);clip=[mapper(v) for v in typ['footprint']]
                xclip.XClip(ref).set_block_clipping_path(clip)
                local=[v-offset for v in clip];bounds=[min(p.x for p in local),min(p.y for p in local),max(p.x for p in local),max(p.y for p in local)]
            else:
                box=bbox.extents(roots,fast=True);offset=box.extmin
                dest.modelspace().add_blockref(context.name,-offset);bounds=[0,0,box.size.x,box.size.y]
            for layer in dest.layers:
                name=layer.dxf.name
                if name in ['A-FURN','A-FIXT-KITN','A-FIXT-TOLT','A-EQPM-MECH'] or 'COMM-EQPM' in name:layer.off()
            dest.styles.new('PHMT-NOTES',dxfattribs={'font':'msyh.ttc'})
            notes=[code+' / CAD-01 SOURCE GEOMETRY / mm',
                   '本文件来自标准层CAD原线位；图向非最终门牌。',
                   '裁剪户型保留整层依赖块；XCLIP以外仍有楼层上下文。' if unit else '原图标准层范围，不推绘首层/缺失楼层。',
                   '部分查看器不支持XCLIP；此时请以同名SVG为阅图主件。',
                   '颜色/墙厚不证明承重或可拆；未合并2025窗改与装修。']
            for n,line in enumerate(notes):dest.modelspace().add_text(line,dxfattribs={'height':150,'style':'PHMT-NOTES'}).set_placement((bounds[2]+900,bounds[3]-n*350))
            dest.set_modelspace_vport(height=bounds[3]-bounds[1]+3000,center=((bounds[0]+bounds[2])/2,(bounds[1]+bounds[3])/2))
            path=self.lib/'cad'/f'{code}.dxf';path.parent.mkdir(exist_ok=True);dest.saveas(path)
            path.write_bytes(path.read_bytes().replace(b'\r\n',b'\n'))
            check=ezdxf.readfile(path);audit=check.audit();assert not audit.errors and not audit.fixes
            self.cad_records.append(dict(id=code,path='cad/'+path.name,units='mm',sha256=sha(path),
                source='references/phmt/'+NAME+'/'+data['source'],sourceSha256=sha(self.source_dxf),
                sourceFloor=bno,sourceRootCount=len(roots),sourceInsert=source_plate.get('sourceInsert'),
                clipped=unit,clippingVerticesInSourceCoordinates=[list(v)[:2] for v in clip] if unit else [],
                underlyingFloorContextIncluded=True,auditErrors=0,auditFixes=0))
        (self.lib/'cad-provenance.json').write_text(json.dumps(dict(format='DXF R2013 / source floor dependencies / mm',files=self.cad_records,
            notes='XCLIP preserves source curves/hatches. Underlying floor context remains in apartment files. Use the checked SVG in viewers without XCLIP support.',
            siteExcluded='No metric site CAD: the G01 site trace has image coordinates.'),ensure_ascii=False,indent=2)+'\n',encoding='utf8')

    def finalize(self):
        record=dict(revision=6,date='2026-12-08',sourceId='CAD-01',sourceDxfSha256=sha(self.source_dxf),
                    adoptedPlates=self.records,openings=self.openings,
                    runtimeGeometryChanged=False,verticalDimensionsInferred=False,
                    geographicOrientationInferred=False,windowChangesMergedIntoCad=False)
        (self.lib/'cad-basis.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
        return record

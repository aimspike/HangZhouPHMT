"""Current PHMT drawing atlas. The report contains final derivatives only.

Original material is reachable through short source identifiers, separately.
No viewer geometry, bake or private source is modified by this builder.
"""
from pathlib import Path
from html import escape as esc
import argparse,csv,hashlib,json,math,re,shutil,subprocess,zipfile
from pypdf import PdfReader,PdfWriter
from atlas_drafting import Drafting
from atlas_cad_basis import CadBasis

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
        sources.append({'id':id,'title':title,'publisher':'本项目派生数据','date':'2026-12-03','url':link,'repo':file,'archive':link,'status':'当前项目表达','privacy':'不含私人合同原照'})
        if id=='M-S':
            sources[-1].update(url=URL+'s/NUM-01.html',archive='../../building-number-20261202/site-environment.json')
    # Supplemental source search is an archive entry, not a change to the
    # adopted apartment geometry or the 21 drawing/report pages.
    from build_89a_source_review import new_catalogue_sources
    sources.extend(new_catalogue_sources())
    from build_standard_floor_atlas import new_catalogue_sources as cad_sources
    sources.extend(cad_sources())
    for s in sources:
        if s['id']=='CAD-01':s['status']='采用六张户型及四张标准层原线位；门牌/竖向/窗改版本另核'
        if s['id'] in ['M-A','M-B','M-C']:s['status']='三维模型参考；本轮二维平面已改采CAD-01，不作为其几何来源'
        s['sha256']=sha(ROOT/s['repo']);s['bytes']=(ROOT/s['repo']).stat().st_size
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








from atlas_site_trace import SITE

# G01 polygons keep their engineering identity. Final display numbers are a
# separate correspondence, with confidence and user/source provenance retained.
NUMBER_REVIEW=read('references/phmt/building-number-20261202/review.json')
for b in SITE['buildings']:
    match=next(r for r in NUMBER_REVIEW['mapping'] if r['engineeringId']==b['id'])
    b.update(engineeringId=b['id'],id=match['finalId'],numberingStatus=match['confidence'])
SITE['numberingReview']='NUM-01'
SITE['officialDoorplateMappingConfirmed']=False












CSS='''*{box-sizing:border-box}body{margin:0;color:#243c48;background:#edf1ed;font:16px/1.75 "Microsoft YaHei",sans-serif}a{color:#236f89;text-underline-offset:3px;overflow-wrap:anywhere}header{padding:35px max(18px,calc((100% - 1120px)/2));background:#203e47;color:#fff}h1{font-size:34px;line-height:1.4;margin:12px 0}header p{color:#d5e2de}nav{max-width:1122px;margin:22px auto;padding:0 15px;display:flex;flex-wrap:wrap;gap:10px 24px}.report{max-width:1122px;margin:auto}.sheet{width:1122px;max-width:100%;height:793px;background:white;position:relative;padding:28px 38px;margin:20px auto;overflow:hidden;break-after:page}.sheet:last-child{break-after:auto}.sheet h2{font-size:25px;margin:4px 0 19px;line-height:1.4;border-bottom:2px solid #458172;padding-bottom:12px}.sheet p{font-size:15px}.sheet table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.7;table-layout:fixed}.sheet td,.sheet th{padding:12px 10px;text-align:left;border-bottom:1px solid #dae2dc;vertical-align:top;overflow-wrap:anywhere}.sheet th{background:#edf3ee}.sheet .two{display:grid;grid-template-columns:1fr 1fr;gap:30px}.sheet footer{position:absolute;bottom:15px;left:38px;right:38px;border-top:1px solid #d7e0d8;padding-top:6px;font-size:11px;color:#627d7f}.drawing-sheet{padding:22px 25px}.drawing-sheet h2{font-size:22px;margin-bottom:2px}.drawing-sheet img{display:block;width:100%;height:610px;object-fit:contain}.source-line{font-size:12px!important;margin:3px 7px!important;line-height:1.7}.callout{background:#eef4ee;border-left:3px solid #4a806b;padding:18px 22px;margin:20px 0}.inventory{max-width:1280px;margin:25px auto;background:#fff;padding:25px}.inventory table{border-collapse:collapse;width:100%;font-size:13px}.inventory td,.inventory th{padding:10px;border-bottom:1px solid #d6dfda;text-align:left}.table-wrap{overflow-x:auto}input,select,button{font:inherit;padding:9px;border:1px solid #a8bcb0;border-radius:3px}.tools{display:flex;gap:15px;flex-wrap:wrap;margin:20px 0}.muted{color:#687f80}a:focus-visible,button:focus-visible,input:focus-visible{outline:3px solid #bd852d}#counts{margin:15px 0}body>footer{max-width:1122px;margin:25px auto;padding:15px;font-size:13px}@media(max-width:700px){h1{font-size:27px}.report{margin:10px}.sheet{height:auto;padding:20px 15px;overflow:visible}.sheet h2{font-size:23px}.sheet .two{grid-template-columns:1fr}.sheet table{display:block;overflow-x:auto;table-layout:auto}.sheet td,.sheet th{min-width:125px}.sheet footer{position:static;margin-top:20px}.drawing-sheet img{height:auto}.inventory{margin:15px 10px;padding:16px}.source-line{font-size:13px!important}}@page{size:A4 landscape;margin:0}@media print{html,body{margin:0;background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}header,nav,body>footer{display:none}.report{margin:0;max-width:none}.sheet{width:297mm;max-width:none;height:210mm;margin:0;box-shadow:none}}'''


# The SVG already carries its own title and drawing frame. Printing a second
# HTML heading shrinks the useful diagram area and makes the fine text smaller.
CSS+='@media print{.drawing-sheet{padding:18px 22px}.drawing-sheet h2{display:none}.drawing-sheet img{height:678px}}'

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
    jsonwrite(LIB/'material-inventory.json',{'date':'2026-12-08','scope':'全部已公开references文件；不含.local/work和被撤下私人原照','hashMode':'UTF-8 text uses LF line endings; binary uses exact bytes','entries':entries,'duplicateGroups':[v for v in groups.values() if len(v)>1]})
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
    LIB.mkdir(parents=True,exist_ok=True);sources=registry();legacy_plans=layouts();cad=CadBasis(ROOT,LIB,URL);plans=cad.plans();entries=inventory(sources);source_pages(sources)
    drafting=Drafting(ROOT,LIB,SITE,URL);drafting.prepare()
    cad.export_cad()
    specs=[]
    def add(code,title,content,src,note):
        if code=='W-CURRENT' or code.startswith('T'):
            content=content.replace('REV.05  ·  2026.12.03','REV.06  ·  2026.12.08').replace(code+' / 05',code+' / 06').replace('2026-12-03','2026-12-08')
        if code=='W-CURRENT':
            content=content.replace('公示调整后立面按原附件图像提取  /  A当前去墙修订另列  /  所有文字置于图外','W01独立版次 / CAD日期未标 / 窗改与项目修订未写回本轮CAD平面')
        write(LIB/'drawings'/f'{code}.svg',content);specs.append({'id':code,'title':title,'svg':f'drawings/{code}.svg','png':f'drawings/{code}.png','sources':[{'id':id,'page':page} for id,page in src],'note':note})
    for id,title in [('S01','小区当前总平'),('S02','小区交通消防配套'),('S03','四栋首层及低层配套')]:add(id,title,drafting.site_drawing(id),[('G01',1),('BN01',None),('NUM-01',None)],'G01仅用于几何/24层；1号东北由用户确认，2/3/4为销售图配准暂定；非实测坐标。')
    for p in plans:
        for side in ['W','E']:
            code=p['id']+'-'+side
            add(code,p['title']+' · CAD图'+('左' if side=='W' else '右')+'侧',cad.adopted_plate('U-'+code,code),[('CAD-01',None)],'墙柱、门窗与功能分区直接沿CAD图册；W/E仅指图左右，不证明地理朝向或门牌。未合并窗改/装修版次。')
    for n in '1234':
        code='ST-'+n
        add(code,'CAD原图'+n+'#标准层',cad.adopted_plate('B-'+n,code),[('CAD-01',None)],'原1/2/4#为3～24层，原3#为10～24层；原图楼号不自动映射最终门牌，未提供楼层不推绘。')
    for p in plans:add(p['id']+'-ELEV',p['title']+'CAD门窗定位与四向核对',cad.elevations(p['id']),[('CAD-01',None),('W01',8+'ABC'.index(p['id']))],'开口跨度直接读CAD符号，不是采购洞口；竖向断开表示窗台/窗顶/门高未知。按图向核对，不虚定地理朝向。')
    window=drafting.window_details(legacy_plans).replace('三类户型 · 调整后窗立面与当前内侧','三类户型 · 2025窗改与项目修订').replace('公示调整后立面按原附件图像提取 / A当前去墙修订单列 / 所有文字置于图外','W01独立版次 / CAD未标修订日期 / 本页不将窗改反写CAD平面').replace('当前项目采用','项目修订另列').replace('W01调整后图 / 当前西边套镜像','W01调整后图 / 按既有A西图向镜像').replace('W01调整后图 / 原公示图向','W01调整后图 / 未与CAD图向合并')
    add('W-CURRENT','2025窗改与项目修订（独立版次）',window,[('W01',8),('W01',9),('W01',10),('M-A',None),('M-B',None),('M-C',None)],'此页为W01窗改及已有项目修订，CAD版次未标，未将竖向分格/内衬墙修订合入本轮CAD平面；平台与阳台不新增封窗。')
    for n in '1234':add('T'+n+'-E','W01原标'+n+'号提升外观与入口',drafting.tower_elevations(n).replace(n+'号楼 · 提升方案外观与入口','W01原标'+n+'号 · 提升方案外观与入口').replace('地理位置与工程编号对应见NUM-01；2/3/4仍配准暂定。','CAD原图号与最终门牌对应待核；地理锚点见NUM-01。'),[('G01',1),('W01',int(n)+1),('W01',11+int(n))],'沿用W01原标楼号的提升图像；与CAD原楼号/最终门牌的对应待核。未取得四向施工立面，不另造窗格。')
    add('E-COMMON','四栋合并外墙做法',drafting.shared_facade(),[('W01',6),('W01',7),('W01',12),('W01',13),('W01',14),('W01',15)],'提取W01标准层与屋顶细部，材料名称置图外；各栋入口另列。')
    cad.finalize()
    provenance=read(LIB/'drawing-provenance.json')
    provenance.update(revision=6,date='2026-12-08',planBasis='cad-basis.json',runtimeGeometryChanged=False)
    jsonwrite(LIB/'drawing-provenance.json',provenance)
    pages=[]
    def page(title,body,cls=''):pages.append(f'<section class="sheet {cls}" data-title="{esc(title)}"><h2>{esc(title)}</h2>{body}</section>')
    page('璞荟铭庭 · 当前平面与外立面图册','<p style="font-size:24px;color:#527a6b;margin:30px 0">CAD六户型 / 四张标准层 / 小区总平 / 公示立面 / 2026.12.08</p>'+table(['对象','当前采用结果','来源'],[['住宅楼','1—4号楼，均地上24层',source_link('G01',1)],['楼号位置','北排西2东1；南排西3东4。1号东北用户确认，其余配准暂定。',source_link('BN01')+' · '+source_link('NUM-01')],['户型及标准层','89A/89B/65C及镜像采用CAD原线位；另列原图1#～4#标准层。',source_link('CAD-01')],['外窗版次','平面沿CAD；2025窗改及A去墙/B-C内衬项目修订单列W-CURRENT，不混入CAD基准',source_link('M-A')+' · '+source_link('M-B')+' · '+source_link('M-C')],['阳台 / 设备平台','保持开放围护，不纳入拟新增封窗',source_link('W01')]])+'<div class="callout">本册只展示最终采用结果及重绘图。原始材料通过简短来源链接查阅，不在正文重复铺图。资料总目录独立提供。</div>')
    page('图纸目录与采用口径','<div class="two"><div><h3>平面图</h3><p>S01 小区总平；S02 交通、消防与配套；S03 四栋首层及低层配套。</p><p>A-W/A-E、B-W/B-E、C-W/C-E：六张CAD图左/右侧户型。ST-1～ST-4：原图四栋标准层，保留楼层范围。W/E不作为最终地理朝向和门牌。</p><h3>立面图</h3><p>A/B/C-ELEV：CAD门窗四向定位，竖向缺件以断开带表示；W-CURRENT：独立窗改版次；T1～T4-E：W01原标楼栋提升图像；E-COMMON：共用外墙细部。</p></div><div><h3>精度与适用范围</h3><p>小区和楼栋轮廓按G01逐项转绘，主楼、低层配套、楼外梯、道路边线分层。户型与标准层沿CAD原线位；轴距、窗符号跨度可追溯，净尺寸未实测。CAD无总平与指北针，不据此修改地理配准。</p><p>CAD墙柱与填充按原图保留，厚墙和填充均不能直接认定承重。旧近似墙线与红斜线图已被CAD基准平面替换；结构性质仍待正式结构图。</p><p>24层有官方依据；3.00m层高、2.80m净高及约2.20m窗顶是模型值，未认定开发商标注尺寸。</p><p>各栋四向施工立面缺件；本册采用公示提升图像，不补造窗格。</p></div></div><div class="callout">相同外墙材料和主楼构件合并到E-COMMON；四栋首层、裙房及雨棚保留各自对应。整栋不以“看起来相同”认定为相同施工图。</div><p>来源：'+source_link('G01',1)+' · '+source_link('W01')+' · '+source_link('M-R')+'</p>')
    for s in specs:
        cad=f' · <a href="cad/{s["id"]}.dxf" download>CAD DXF</a>' if (LIB/'cad'/f'{s["id"]}.dxf').exists() else ''
        links=' · '.join(source_link(v['id'],v['page']) for v in s['sources'])
        page(s['id']+' · '+s['title'],f'<a class="drawing-zoom" href="{s["svg"]}" target="_blank" title="打开全幅矢量图"><img loading="lazy" decoding="async" src="{s["svg"]}" alt="{esc(s["title"])}"></a><p class="source-line">出处：{links}　　<a href="{s["svg"]}" download>SVG</a> · <a href="{s["png"]}" download>PNG</a>{cad}</p><p class="source-line">{esc(s["note"])}</p>','drawing-sheet')
    page('采用结论与交付核对项目',table(['项目','当前结论','还需对应的正式资料'],[['小区与楼层','四栋24层及几何采用G01；1号东北用户确认，2/3/4配准暂定。','完整测量坐标、各栋最终门牌对应'],['户型建筑','采用CAD六户型及四标准层；窗改/装修独立，不推绘缺失楼层。','门窗表、实测净尺寸、批准变更及竣工节点'],['承重 / 结构','保留CAD墙柱线与填充，不能按颜色和厚度认定承重。','结构平面、墙柱表和结构变更'],['开发商门窗','建筑外窗与入户门作为交付核对项，套内门洞单列。','门框门扇、玻璃五金、性能、安装责任和合同交付标准'],['外立面','外墙和入口按公示提升图像复核；完整四向施工图缺件。','四向施工立面，尤其北立面与机房、首层细部']])+'<p class="source-line">出处：'+source_link('G01',1)+' · '+source_link('W01')+' · '+source_link('M-R')+'</p><div class="callout">本册“当前”指项目当前采用表达，不是对未取得资料的竣工验收认定。所有原始数据只从来源短链接进入。</div>')
    total=len(pages)
    pages=[p.replace('</section>',f'<footer>璞荟铭庭 · 当前图册 · 2026-12-08　{n+1} / {total}</footer></section>') for n,p in enumerate(pages)]
    header='<header><small>PHMT / CURRENT DRAWING ATLAS</small><h1>现在的户型、小区与楼栋立面</h1><p>只保留当前采用结果；原始出处以简短链接呈现。</p></header>'
    nav='<nav><a href="current-atlas.pdf" target="_blank" rel="noopener">完整图册 PDF ↗</a><a href="current-atlas.zip" download>全部重绘图 ZIP</a><a href="inventory.html">资料总目录</a><a href="manifest.json">图纸数据目录</a><a href="drawing-provenance.json">制图与原图核对</a><a href="cad-provenance.json">CAD文件目录</a><a href="README.md">文字说明</a><a href="s/NUM-01.html">楼号与原总平问题记录</a><a data-standard-cad href="../standard-floor-cad-20261207/">CAD基准图册及原件出处</a><a data-89a-sources href="../89a-source-review-20261207/">89A高清原图与资料补查</a></nav>'
    write(LIB/'index.html',html_shell('璞荟铭庭当前图册',header+nav+'<main class="report">'+''.join(pages)+'</main><script>addEventListener("beforeprint",()=>document.querySelectorAll(".sheet img").forEach(i=>i.loading="eager"))</script><footer>原始整页与历史方案保留在来源链接；本册仅提取提升方案及调整后图像，说明文字移到图外。所有来源链接均可追溯到发布方及已归档公开副本。</footer>'))
    manifest={'date':'2026-12-08','title':'璞荟铭庭当前平面与外立面图册','baselineCommit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),'reportPages':total,'drawings':specs,'sources':sources,'plans':plans,'site':SITE,'inventoryCount':len(entries),'originalDataInReport':False,'sourceDerivedFinalImages':True,'drawingRevision':6,'drawingMethod':'source image extraction + editable SVG/CAD linework; protected illustration and separate annotation zones','sourceLinkStyle':'short identifiers with separate source landing pages','bearingConfirmed':False,'buildingFloorCount':24,'furnitureIncluded':False,'runtimeChanged':False,'runtimeChangeScope':'2D atlas only; CAD-01 replaces model-derived apartment plans. Viewer geometry and bakes unchanged.', 'cadBasis':'cad-basis.json', 'planBasis':'CAD-01 original coordinates', 'windowRevisionMergedIntoCad':False, 'sourceNumberingIsFinalDoorplate':False}
    jsonwrite(LIB/'manifest.json',manifest)
    write(LIB/'README.md',f"""# 璞荟铭庭当前平面与外立面图册 · REV.06

[在线图册](index.html) · [{total}页PDF](current-atlas.pdf) · [完整图纸包](current-atlas.zip) · [全部资料目录](inventory.html)

2026-12-08。{len(specs)}张SVG/PNG：六张CAD户型、四张CAD标准层、小区三图、三张CAD门窗四向定位、独立窗改页、四栋公示提升图与合并外墙做法。

本轮按用户要求，以[标准层CAD图册](../standard-floor-cad-20261207/)修正六张原模型近似平面。墙柱/门窗/填充及分区保留CAD图册原线位，W/E仅指CAD左右，不证明最终门牌或地理朝向。ST-1/2/4为原图3～24层，ST-3为10～24层；首层/缺失楼层不推绘。

- CAD-01是二维平面几何依据；总轴距A6200×12500、B9600×8600、C6100×9900mm，不是净尺寸或面积。
- A/B/C-ELEV按CAD门窗块定位；宽度是符号平面跨度，竖向尺寸未知用断开定位带表示，不冒充窗高/窗台/下单尺寸。
- W-CURRENT保留W01公示窗改与既有项目修订，作为独立版本。未标版次的CAD没有自动合并2025窗改、A去墙或B/C内衬方案。
- 小区三图仍用G01/BN01/NUM-01；1号东北用户确认，2/3/4配准暂定。CAD没有总平/指北针，不据其图签替换最终楼号。
- 提升外观仍用W01真实可见图像；原标楼号与CAD原楼号/最终门牌的对应待核。完整四向施工立面缺件，不编造窗格。
- 原墙柱和填充不证明承重或可拆。阳台和设备平台不新增封窗。三维模型、家具、光照与正式release本轮不改。

10个DXF直接保留清理源CAD的楼层依赖。六个户型文件用XCLIP裁剪，底层保留整层上下文；不支持XCLIP的查看器应使用同名SVG阅图。原私有DWG不入包。出处通过CAD-01等短链接查阅，正文不放原始整页。

图纸逐项对应见[cad-basis.json](cad-basis.json)，开口符号与CAD块句柄可追溯；[CAD目录](cad-provenance.json)。资料目录共{len(entries)}项，原公开资料原位保留。

重建：`python scripts/build_current_atlas.py` → `node scripts/export-current-atlas.cjs` → `python scripts/build_current_atlas.py --finalize`。
""")
    print(json.dumps({'pages':total,'drawings':len(specs),'inventory':len(entries),'sources':len(sources)}))


def finalize():
    data=json.loads((LIB/'manifest.json').read_text(encoding='utf-8'));pdf=PdfReader(LIB/'current-atlas.pdf');assert len(pdf.pages)==data['reportPages'];out=PdfWriter();out.append(pdf,import_outline=False)
    out.add_outline_item('采用结果',0);out.add_outline_item('图纸目录',1)
    for i,d in enumerate(data['drawings']):out.add_outline_item(d['id']+' '+d['title'],i+2)
    out.add_outline_item('交付核对',data['reportPages']-1);out.add_metadata({'/Title':data['title'],'/Author':'PHMT Library','/Subject':'Final adopted data only; short source links'})
    with (LIB/'current-atlas.pdf').open('wb') as f:out.write(f)
    package_assets()


def refresh_inventory():
    """Add a source archive without re-exporting adopted drawings/CAD/PDF."""
    from build_89a_source_review import new_catalogue_sources
    from build_standard_floor_atlas import new_catalogue_sources as cad_sources
    extra=new_catalogue_sources()+cad_sources();assert len(extra)==3
    data=read(LIB/'manifest.json')
    sources=[s for s in data['sources'] if s['id'] not in {e['id'] for e in extra}]+extra
    if data.get('drawingRevision',0)>=6:
        next(s for s in sources if s['id']=='CAD-01')['status']='采用六张户型及四张标准层原线位；门牌/竖向/窗改版本另核'
    entries=inventory(sources);source_pages(extra)
    data.update(sources=sources,inventoryCount=len(entries),inventoryUpdated='2026-12-07',supplementalSourceSearch='89a-source-review-20261207')
    jsonwrite(LIB/'manifest.json',data)
    path=LIB/'index.html';html=path.read_text(encoding='utf8')
    if 'data-89a-sources' not in html:html=html.replace('</nav>','<a data-standard-cad href="../standard-floor-cad-20261207/">CAD基准图册及原件出处</a><a data-89a-sources href="../89a-source-review-20261207/">89A高清原图与资料补查</a></nav>',1)
    if 'data-standard-cad' not in html:html=html.replace('</nav>','<a data-standard-cad href="../standard-floor-cad-20261207/">标准层CAD平面审核 · 6户型 / 4整层</a></nav>',1)
    write(path,html)
    path=LIB/'README.md';md=path.read_text(encoding='utf8');md=re.sub(r'资料目录共\d+项','资料目录共'+str(len(entries))+'项',md)
    if '2026-12-07补查' not in md:md+='\n\n2026-12-07补查：[89A高清销售原图与尺寸依据核对](../89a-source-review-20261207/README.md)。新增同图1264×1358版本，并单独提取W01第8页原JPEG；未取得更高等级的正式施工图。本次只补来源目录，不改变本册PDF、SVG、PNG、CAD或三维。\n'
    if data.get('drawingRevision',0)<6 and '2026-12-07标准层CAD' not in md:md+='\n\n2026-12-07标准层CAD：[用户提供CAD直接生成的6张户型与4张整层审核图](../standard-floor-cad-20261207/README.md)。CAD-01保留原图号与原线位；原件本地私有，公开清理DXF不含未用个人姓名图签。未替换本册旧版几何或三维，待用户审核新图。\n'
    write(path,md);package_assets()
    print(json.dumps({'inventoryCount':len(entries),'sourceCount':len(sources),'drawingsCadPdfReexported':False}))


def package_assets():
    # Hash/ZIP must describe the same bytes that GitHub serves after checkout.
    # Several independent exporters use Windows text defaults; normalize before
    # packaging, not just when comparing a download in validation.
    for p in LIB.rglob('*'):
        if p.is_file() and p.suffix in ['.json','.csv','.md','.svg','.html','.dxf']:
            raw=p.read_bytes();normalized=raw.replace(b'\r\n',b'\n')
            if normalized!=raw:p.write_bytes(normalized)
    files=sorted(p for p in LIB.rglob('*') if p.is_file() and p.name not in ['current-atlas.zip','assets.sha256.json'])
    hashes={p.relative_to(LIB).as_posix():sha(p) for p in files};jsonwrite(LIB/'assets.sha256.json',hashes)
    with zipfile.ZipFile(LIB/'current-atlas.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in files+[LIB/'assets.sha256.json']:
            info=zipfile.ZipInfo(NAME+'/'+p.relative_to(LIB).as_posix(),(2026,12,8,0,0,0));z.writestr(info,p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
    shutil.copytree(LIB,PUBLIC,dirs_exist_ok=True);print(json.dumps({'resources':len(files)+2,'zipBytes':(LIB/'current-atlas.zip').stat().st_size}))


if __name__=='__main__':
    args=argparse.ArgumentParser();mode=args.add_mutually_exclusive_group();mode.add_argument('--finalize',action='store_true');mode.add_argument('--refresh-inventory',action='store_true')
    options=args.parse_args()
    if options.finalize:finalize()
    elif options.refresh_inventory:refresh_inventory()
    else:build()

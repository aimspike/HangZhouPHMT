"""Publish the 2026-12-07 89A source search, without changing drawing geometry.

The high resolution sales JPEG is downloaded once and kept byte-for-byte.
W01's dimensioned plan is an exact embedded JPEG extraction, not a new source.
HTML only shows adopted findings; short source pages hold the original images.
"""
from pathlib import Path
from html import escape as esc
import hashlib,json,shutil,sys,zipfile
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
NAME='89a-source-review-20261207'
LIB=ROOT/'references/phmt'/NAME
PUBLIC=ROOT/'docs/library'/NAME
W01='references/phmt/window-change-2025/files/W01-facade-window-optimization-20250825.pdf'
HQ_URL='https://pic4.ajkimg.com/display/58ajk/9578ddad384adc6014a0f8b338cb445d/2000x2000.jpg'
HQ_PAGE='https://mfang.58.com/hz/loupan/59112692/huxing/850917/'

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,s):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf8',newline='\n')
def js(p,data):write(p,json.dumps(data,ensure_ascii=False,indent=2)+'\n')
def fitz_module():
    try:import pymupdf
    except ImportError:
        sys.path.insert(0,'C:/PHMT/work/privacy-runtime');import pymupdf
    return pymupdf

CSS='''*{box-sizing:border-box}body{margin:0;background:#f1f3f1;color:#243b42;font:17px/1.8 "Microsoft YaHei",sans-serif}header{background:#233f47;color:white;padding:40px max(22px,calc((100% - 1080px)/2))}header p{color:#d8e5e1}h1{font-size:32px;line-height:1.45}main,nav,footer{max-width:1124px;margin:auto;padding:24px 22px}a{color:#226a81;text-underline-offset:3px;overflow-wrap:anywhere}header a{color:#e1eee8}nav{display:flex;gap:18px;flex-wrap:wrap;padding-bottom:0}.card{background:white;border:1px solid #dce4df;border-radius:8px;padding:24px;margin:20px 0}.grid{display:grid;grid-template-columns:1fr 1fr;gap:22px}.tag{display:inline-block;background:#e6efeb;color:#325c50;padding:2px 10px;border-radius:3px;font-size:14px}.warning{border-left:4px solid #b68a3e;padding:16px 20px;background:#fbf5e8}h2{font-size:23px;margin-top:0}h3{font-size:19px}td,th{text-align:left;vertical-align:top;border-bottom:1px solid #dce4df;padding:13px 12px}th{background:#e9f0ec}table{border-collapse:collapse;width:100%;font-size:15px}img{display:block;max-width:100%;height:auto;margin:25px auto;background:white}.source-art{max-height:1400px;object-fit:contain}.muted{color:#667b7d;font-size:14px;overflow-wrap:anywhere}.table-wrap{overflow-x:auto}li{margin-bottom:10px}a:focus-visible{outline:3px solid #c99737}@media(max-width:650px){h1{font-size:26px}.grid{grid-template-columns:1fr}.card{padding:18px}main,nav,footer{padding:18px 14px}table{min-width:650px}}'''
def shell(title,body):return '<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+esc(title)+'</title><style>'+CSS+'</style>'+body+'</html>'

def new_catalogue_sources():
    manifest=LIB/'manifest.json'
    if not manifest.exists():return []
    data=json.loads(manifest.read_text(encoding='utf8'))
    return [dict(id=a['id'],title=a['title'],publisher=a['publisher'],date=a['published'],url=a['sourcePage'],repo=f'references/phmt/{NAME}/'+a['file'],archive=f'../../{NAME}/s/{a["id"]}.html',status=a['adoption'],privacy=a['privacy'],sha256=a['sha256'],bytes=a['bytes']) for a in data['assets']]

def build():
    (LIB/'files').mkdir(parents=True,exist_ok=True)
    hq=LIB/'files/A89-HQ-sales-1264x1358.jpg'
    if not hq.exists():shutil.copyfile(ROOT/'work/89a-search-20261207/58-a-large.jpg',hq)
    fitz=fitz_module()
    with fitz.open(ROOT/W01) as doc:
        image=doc.extract_image(52);assert image['ext']=='jpeg'
        assert doc[7].get_image_rects(52)
        raw=image['image'];rects=[list(r) for r in doc[7].get_image_rects(52)]
    dim=LIB/'files/A89-DIM-W01-page08-xref52.jpg';dim.write_bytes(raw)
    assets=[
      dict(id='A89-HQ',title='89A销售户型高清图',file='files/'+hq.name,publisher='58爱房 / 安居客平台',published='原图发布日期未标注；2026-12-07取得',sourcePage=HQ_PAGE,downloadUrl=HQ_URL,
        pageImageUrl='https://pic4.ajkimg.com/display/58ajk/9578ddad384adc6014a0f8b338cb445d/960x640.jpg',
        method='Public page exposes the image hash and 960x640 rendition. Requested a larger public image-server rendition of that same hash; stored the returned JPEG bytes without local upscaling, tracing, cropping, watermark removal or AI processing.',
        adoption='采用作布局、墙线及门窗符号的高清对照；无尺寸链，不提升为施工图',
        orientation='原销售图向，厨房在图左上；与当前项目A-W为镜像关系，门牌地理朝向未核准',
        limitations=['服务器返回1264×1358，不代表有新增施工精度或可辨的原始出图比例。','不含尺寸链、图签、图号或可确认的开发商首发信息。','与原库H01同一图像内容，不是独立证据；不能据此确认落地窗竣工版本。'],
        privacy='整图目视未见签名、购房人信息、合同章或个人账号；EXIF为空。'),
      dict(id='A89-DIM',title='89A带尺寸户型原图（W01第8页）',file='files/'+dim.name,publisher='杭州滨江城建发展有限公司公示署名；社区资料站转载',published='2025-08-25公示附件；2026-12-07单图提取',sourcePage='https://phmt.site/forum.php?mod=viewthread&tid=36&from=portal',
        sourcePdf=W01,sourcePdfSha256=sha(ROOT/W01),page=8,xref=52,pageRects=rects,
        method='Exact embedded JPEG bytes extracted from the existing public archived W01 PDF; no re-render, tracing, crop, mirror or AI upscaling. This is an easier-to-open extract, not a newly found construction drawing.',
        adoption='优先作原标尺寸链及公示户型布局依据；与2025改窗文字合读',
        orientation='原公示东边套图向，当前项目A-W为整体镜像',
        limitations=['来自已归档附件，此次只是直接提取，不能算新增独立来源。','没有完整内墙定位、门窗净尺寸、结构墙柱表或竣工图签。','第8页平面必须与同页改窗说明及立面合读，不能把平面符号当成最终门窗表。'],
        privacy='原图只含房间与尺寸，目视未见个人身份字段；JPEG保持原字节。')]
    for a in assets:
        p=LIB/a['file'];im=Image.open(p);a.update(width=im.width,height=im.height,bytes=p.stat().st_size,sha256=sha(p),exifFields=len(im.getexif()))
    assert (assets[0]['width'],assets[0]['height'])==(1264,1358)
    old=Image.open(ROOT/'references/phmt/drawings/files/H01-type-A-89-anjuke.jpg')
    checks=[
      dict(id='PHMT-13',title='小区户型图信息 / 1至4幢设计图纸',url='https://phmt.site/forum.php?mod=viewthread&tid=13',status='仅首页摘要可见；帖子明确提示未登录无权访问；附件未取得',adopted=False,importance='最接近正式图纸的现有线索。未绕过权限、未用搜索摘要充当附件内容。'),
      dict(id='KJL-89',title='酷家乐同名89.00㎡',url='https://www.kujiale.com/huxing/detail/3FO3K0IG86VG',status='公开预览可见，图面北侧链2137/2771/1819，与公示1900/2600/1700不一致；平台未证明为同一尺寸口径',adopted=False,importance='仅作第三方建模线索；标示71.2㎡套内，不能作为测绘结论。'),
      dict(id='KJL-893',title='酷家乐同名89.30㎡',url='https://yun.kujiale.com/huxing/detail/3FO3K6T28HNC',status='公开预览可见，平台评测明确写“本户型没有大门”；图面/尺寸不完整',adopted=False,importance='未把有尺寸数字等同于真实建筑尺寸。'),
      dict(id='LP',title='楼盘网户型目录',url='https://hz.loupan.com/layout/list-7165191.html',status='当前目录只列89B与65C，未得到89A',adopted=False),
      dict(id='TMSF',title='透明售房网楼盘相册',url='https://www.tmsf.com/newhouse/property_33_2629010860_pics.htm',status='浏览器实际打开仅有1张效果图，2024-09-03更新；项目主页未见89A尺寸图',adopted=False),
      dict(id='AJK',title='安居客户型目录',url='https://hz.fang.anjuke.com/loupan/huxing-526834.html',status='验证码页面；没有解题或规避。通过公开58爱房同户型页取得同图高清版本。',adopted=False),
      dict(id='FANG',title='房天下楼盘页',url='https://hz.newhouse.fang.com/loupan/2010201150.htm',status='页面主力户型字段为暂无；未取得更准确的89A尺寸图',adopted=False),
      dict(id='FOCUS',title='搜狐焦点楼盘页',url='https://hz.focus.cn/loupan/110153098.html',status='已打开公开页；未核到可替代W01的89A正式尺寸图',adopted=False)]
    chains={'north':[1900,2600,1700],'south':[3000,3200],'west':[2900,3500,1200,3400,1500],'east':[700,2200,3500,1800,3600,700]}
    assert sum(chains['north'])==sum(chains['south'])==6200 and sum(chains['west'])==sum(chains['east'])==12500
    data=dict(date='2026-12-07',title='89A户型原始资料补查',assets=assets,candidates=checks,sourceDimensionChainsMm=chains,dimensionNote='按A89-DIM原公示图向转录外侧尺寸链，非净尺寸或新实测。当前A-W镜像时东西互换，北链顺序反转。',
      comparison=dict(oldFile='references/phmt/drawings/files/H01-type-A-89-anjuke.jpg',oldSha256=sha(ROOT/'references/phmt/drawings/files/H01-type-A-89-anjuke.jpg'),oldWidth=old.width,oldHeight=old.height,newWidth=1264,newHeight=1358,linearWidthRatio=round(1264/old.width,3),pixelCountRatio=round(1264*1358/(old.width*old.height),3),sameImageHashInProvider=True,independentCorroboration=False),
      finding='新取得同一销售图的更大服务器版本；未取得更高证据等级的正式89A建筑/结构施工图或竣工图。W01仍优先作公示标注尺寸依据。',
      search=dict(engines=['360搜索','搜狗搜索'],queries=['璞荟铭庭 户型图','璞荟铭庭 89 A 户型 尺寸','璞荟铭庭 建筑 平面图 图纸 89','璞荟铭庭 户型 公示 附件','璞荟铭庭 户型图 site:phmt.site'],notes='查询结果用于发现原站；结论依据实际访问的公开源站和图像。Bing返回大量非本项目结果而排除；网页检索工具网关失败后使用公开搜索页及浏览器。未归档搜索引擎AI摘要或推荐户型为事实。'),
      newIndependentConstructionSource=False,geometryOrBakesChanged=False,privateOriginalIncluded=False)
    js(LIB/'manifest.json',data)
    for a in assets:
        pdf_link='<a href="../../window-change-2025/files/W01-facade-window-optimization-20250825.pdf#page=8">W01完整附件第8页</a>' if a['id']=='A89-DIM' else ''
        body='<header><small>PHMT / SOURCE '+a['id']+'</small><h1>'+a['title']+'</h1><p>'+a['publisher']+'</p></header><nav><a href="../">回到本次核对</a><a href="../'+a['file']+'" download>下载原图</a><a href="'+esc(a['sourcePage'])+'">原始出处</a>'+pdf_link+'</nav><main><div class="card"><p><strong>'+a['adoption']+'</strong></p><p>'+a['orientation']+'</p><p class="muted">'+str(a['width'])+'×'+str(a['height'])+'像素 · '+str(a['bytes'])+'字节</p><ul>'+''.join('<li>'+esc(v)+'</li>' for v in a['limitations'])+'</ul></div><img class="source-art" src="../'+a['file']+'" alt="'+esc(a['title'])+'"><p class="muted">SHA256：'+a['sha256']+'</p></main>'
        write(LIB/'s'/f'{a["id"]}.html',shell(a['title'],body))
    rows=''.join('<tr><td>'+c['id']+'</td><td><a href="'+esc(c['url'])+'">'+esc(c['title'])+'</a></td><td>'+esc(c['status'])+'</td><td>未作为新增尺寸依据</td></tr>' for c in checks)
    body='''<header><small>PHMT / 2026.12.07</small><h1>89A户型原始资料补查</h1><p>取得更清楚的销售图，核对尺寸依据与未取得的正式图纸。</p></header><nav><a href="../current-atlas-20261202/">当前图册</a><a href="../current-atlas-20261202/inventory.html">全部资料目录</a><a href="sources.zip" download>本次资料包 ZIP</a><a href="manifest.json">来源与哈希</a></nav><main><div class="warning"><strong>本次结论：</strong>新取得1264×1358销售图，原库为500×537；是同图更大版本，不是新增施工图。当前仍没有公开取得的完整89A建筑施工平面、墙柱表和竣工门窗表。</div><div class="grid"><section class="card"><span class="tag">A89-HQ / 新取得高清版本</span><h2>看清布局和门窗符号</h2><p>58爱房 / 安居客同图，更大服务器JPEG。未做本地放大、AI修补、描线、去水印或镜像。</p><p>不含尺寸链；可核对门洞、墙线及家具示意，不能按像素确定净尺寸。</p><p><a href="s/A89-HQ.html">A89-HQ · 查看来源与原图</a></p></section><section class="card"><span class="tag">A89-DIM / 既有依据单图提取</span><h2>核对原标尺寸</h2><p>W01公示附件第8页户型图，590×779。直接保留原PDF内JPEG字节，便于单独打开；本次没有把它算作新发现。</p><p>北链1900 / 2600 / 1700；南链3000 / 3200。左右进深链均合计12500mm。</p><p><a href="s/A89-DIM.html">A89-DIM · 查看来源与原图</a></p></section></div><section class="card"><h2>采用口径</h2><p>带尺寸公示图优先用于外侧标注链，高清销售图用于布局细节对照。二者均非完整竣工施工图，尺寸口径、内墙定位、净宽和结构性质仍须正式资料。</p><p>两图均为原东边套图向，当前项目A-W为镜像关系。原公示尺寸链与高清销售图不能直接按图面像素互相换算；承重性质也不能由墙粗认定。</p><p>落地窗仍结合2025公示文字及立面；A当前去内衬墙是用户方案修订。生活阳台和设备平台不采用未来封窗。本次不改三维、墙线或烘焙。</p></section><section class="card"><h2>已核查的其它线索</h2><p>“有尺寸数字”不等于“可确认的建筑尺寸”。下面列出本次实际访问结果，受限附件不记为已取得。</p><div class="table-wrap"><table><thead><tr><th>编号</th><th>原站入口</th><th>核查结果</th><th>处理</th></tr></thead><tbody>'''+rows+'''</tbody></table></div></section></main><footer>日期：2026-12-07。原下载HTML、搜索结果和临时文件在本地work留存；公开包仅含核对结论和无个人字段的两张图。原库文件保留。</footer>'''
    write(LIB/'index.html',shell('89A户型原始资料补查',body))
    write(LIB/'README.md','''# 89A户型原始资料补查（2026-12-07）

[图文核对](index.html) · [资料包](sources.zip) · [详细来源、访问结果与SHA256](manifest.json)

本次取得同一销售图的1264×1358版本，原H01为500×537；未发现可公开取得且证据等级更高的正式89A施工或竣工平面。清晰度提高不能当成尺寸精度提高。

- [A89-HQ：高清销售原图](files/A89-HQ-sales-1264x1358.jpg)：从58爱房A户型公开页定位原图hash，再请求其公共图像服务的大尺寸版本。原JPEG字节不改；无尺寸链，开发商首发未核。
- [A89-DIM：带尺寸公示户型原图](files/A89-DIM-W01-page08-xref52.jpg)：W01第8页xref52的原JPEG，590×779；既有来源单图提取，不计新增独立发现。北1900/2600/1700，南3000/3200，两侧进深链12500mm；原东边套图向。
- 原公示完整页从短入口[A89-DIM](s/A89-DIM.html)查阅。精确内墙线、墙厚、门窗净宽和结构属性仍缺正式依据。
- 酷家乐同名89.00㎡/89.30㎡分别存在尺寸口径不明、缺入户门问题，不用于替换原标尺寸。phmt.site的1—4幢设计图纸仍需登录；未取得附件。
- 透明售房网公开相册只见1张效果图。楼盘网当前目录只有89B和65C。其它实际访问结果见manifest。

没有AI放大、重绘、去水印、镜像、内插补细节；私有合同原照不进入此包。原模型、原资料和烘焙不改，release不推进。

重建：`python scripts/build_89a_source_review.py`。首次从已核下载件写入高清JPEG后，后续重建使用归档文件；不会重新请求网络覆盖原字节。
''')
    files=sorted(p for p in LIB.rglob('*') if p.is_file() and p.name not in ['assets.sha256.json','sources.zip'])
    js(LIB/'assets.sha256.json',{p.relative_to(LIB).as_posix():sha(p) for p in files})
    with zipfile.ZipFile(LIB/'sources.zip','w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for p in files+[LIB/'assets.sha256.json']:
            info=zipfile.ZipInfo(NAME+'/'+p.relative_to(LIB).as_posix(),(2026,12,7,0,0,0));z.writestr(info,p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED)
    shutil.copytree(LIB,PUBLIC,dirs_exist_ok=True)
    print(json.dumps({'newHighResolutionSalesImage':[1264,1358],'existingDimensionedPlanExtract':[590,779],'assets':len(assets),'newIndependentConstructionSource':False,'files':len(files)+2}))

if __name__=='__main__':build()

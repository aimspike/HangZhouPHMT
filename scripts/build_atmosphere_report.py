"""Package actual browser captures; only WebP encoding and comparison layout."""
from pathlib import Path
import hashlib,json
from PIL import Image,ImageDraw,ImageFont

root=Path(__file__).resolve().parents[1];work=root/'work/atmosphere'
out=root/'docs/quality-report/atmosphere';out.mkdir(exist_ok=True)
before=json.loads((work/'before/captures.json').read_text());after=json.loads((work/'after/captures.json').read_text())
records=[]
for b,a in zip(before,after):
    assert b['name']==a['name']
    device,room,time,lights=Path(a['name']).stem.split('-')
    record={'device':device,'room':room,'time':time,'lights':lights,'beforeExposure':b['exposure']['exposure'],'afterExposure':a['exposure']['exposure'],'auto':a['auto']}
    for stage in ('before','after'):
        name=stage+'-'+Path(a['name']).stem+'.webp'
        im=Image.open(work/stage/a['name']);im.save(out/name,'WEBP',quality=94,method=6)
        record[stage]=name
    records.append(record)
manifest={'baselineCommit':'43de32a','scope':'Actual settled WebGL1 canvas; PC1280x900/mobile390x844 simulation, no light/exposure retouch','records':records}
(out/'captures.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
font=ImageFont.truetype('C:/Windows/Fonts/msyh.ttc',25)
for topic,keys in {'exposure':[('living','morning','off'),('living','dusk','off'),('living','noon','on')],'details':[('sink','noon','off'),('window','noon','off'),('sky','dusk','off')]}.items():
    sheet=Image.new('RGB',(1920,3*742),'#edf1ed');draw=ImageDraw.Draw(sheet)
    for i,(room,time,lights) in enumerate(keys):
        record=next(r for r in records if r['device']=='pc' and (r['room'],r['time'],r['lights'])==(room,time,lights))
        label={'morning':'清晨','noon':'正午','dusk':'黄昏'}[time]+' / '+{'living':'客厅','sink':'厨房台盆','window':'窗边','sky':'天空'}[room]+' / '+('开灯' if lights=='on' else '关灯')
        for j,stage in enumerate(('before','after')):
            draw.text((j*960+20,i*742+12),label+' · '+('调整前' if stage=='before' else '调整后'),font=font,fill='#243a31')
            im=Image.open(out/record[stage]);im.thumbnail((960,675));sheet.paste(im,(j*960+(960-im.width)//2,i*742+58))
    sheet.save(out/(topic+'-overview.jpg'),quality=93)

page='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>自适应曝光与晨昏天空 · 实际画面对比</title>
<style>*{box-sizing:border-box}body{margin:0;background:#edf1ed;color:#21372e;font:16px/1.7 system-ui,"Microsoft YaHei",sans-serif}main{max-width:1400px;margin:auto;padding:30px 24px 70px}a{color:#246c57}h1{font-size:32px;line-height:1.35;margin:15px 0}p{max-width:1000px}nav{display:flex;gap:22px;flex-wrap:wrap}.lead{font-size:18px;color:#456052}.controls{display:flex;gap:14px;flex-wrap:wrap;background:white;padding:20px;border-radius:12px;margin:26px 0}label{display:grid;gap:5px;font-size:13px}select{font:inherit;padding:10px;min-width:120px;border:1px solid #afc5b7;border-radius:5px;background:white;color:inherit}figure{margin:0;background:white;border:1px solid #cfdbd1;border-radius:9px;overflow:hidden}figcaption{padding:12px 17px;font-weight:650}.pair{display:grid;grid-template-columns:1fr 1fr;gap:16px;align-items:start}.pair img{display:block;width:100%;height:auto}.pair.mobile{max-width:800px;margin:auto}.meta{font-size:14px;padding:12px 17px;color:#50685c}small{color:#50685c}h2{margin-top:40px;font-size:23px}.facts{display:grid;grid-template-columns:repeat(3,1fr);gap:15px}.facts article{background:#fff;padding:20px;border-radius:9px}.facts h3{margin:0 0 8px;font-size:18px}.facts p{margin:0}.downloads{margin-top:16px;display:flex;flex-wrap:wrap;gap:20px}@media(max-width:650px){main{padding:22px 14px 45px}h1{font-size:26px}.controls{padding:14px;gap:9px}select{min-width:100px}.pair{grid-template-columns:1fr}.facts{grid-template-columns:1fr}.pair.mobile{max-width:390px}}
</style><main><nav><a href="../?decor=a">进入 main 测试页</a><a href="./">效果报告目录</a><a href="atmosphere/captures.json">画面与曝光记录</a></nav>
<h1>自适应曝光、晨昏天空与接缝修正</h1><p class="lead">清晨与黄昏关灯时提亮室内，白天开灯时压低曝光。镜头根据所见画面平滑适应，保留自然的明暗层次。</p>
<p>左图为本轮修改前，右图为当前 main。同一机位、画质、时段和灯光倍率；等待烘焙、反射加载及曝光收敛后采集真实 WebGL 画布。仅编码和排版，没有后期补光或改亮度。手机为390×844浏览器模拟，未宣称真机微信验证。</p>
<div class="controls"><label>设备<select id="device"><option value="pc">桌面</option><option value="mobile">手机模拟</option></select></label><label>画面<select id="room"><option value="living">客厅</option><option value="kitchen">厨房</option><option value="master">主卧</option><option value="second">次卧</option><option value="balcony">阳台</option><option value="sink">厨房台盆近景</option><option value="window">落地窗近景</option><option value="sky">天空近景</option></select></label><label>时段<select id="time"><option value="morning">清晨</option><option value="noon">正午</option><option value="dusk">黄昏</option><option value="night">夜晚</option></select></label><label>灯状态<select id="lights"><option value="off">关灯</option><option value="on">开灯</option></select></label></div>
<div class="pair" id="pair"><figure><figcaption>调整前 · 每时段固定曝光</figcaption><a id="beforeLink"><img id="before" alt="同机位调整前画布"></a><div class="meta" id="beforeMeta"></div></figure><figure><figcaption>调整后 · 平滑自适应曝光</figcaption><a id="afterLink"><img id="after" alt="同机位调整后画布"></a><div class="meta" id="afterMeta"></div></figure></div><p id="caption"></p>
<div class="downloads"><a href="atmosphere/exposure-overview.jpg">曝光前后对比总览</a><a href="atmosphere/details-overview.jpg">台盆 / 窗边 / 天空总览</a></div>
<h2>本轮调整</h2><div class="facts"><article><h3>画面测光与平滑过渡</h3><p>按画面中间亮度调整曝光，减少窗外和灯具极亮像素干扰。开关灯、转头与跨房间均渐变；关灯夜景保留暗度，不无限拉亮。总览和二维沿用原曝光。</p></article><article><h3>天空与太阳保持协调</h3><p>清晨暖橙粉朝霞、黄昏橙紫晚霞，正午蓝天白云。云开关和夜景保持，太阳方向、时刻和建筑墙线未改变。天空是程序化场景，不是实景照片。</p></article><article><h3>实际接头与烘焙修正</h3><p>厨房台面和盆腔增加照明采样，接头去掉退缩圆角；天空/灯具/AO有限邻域降噪。建筑433个面各留4像素缓冲、过滤后扩边，修复窗边跨图集采样。全量重算124张照明/AO/反射。</p></article></div>
<p><small>仍采用单HTML / WebGL1实时渲染与离线烘焙。画布亮度统计不是照度；固定烘焙适用原门配置及材质，修改后仍使用既有回退。单HTML约46.7MB，首次加载和解析仍有成本。保存与账号同步继续暂停，仅更新main测试版，release未发布。</small></p></main>
<script>const records=__RECORDS__,ids=['device','room','time','lights'],$=id=>document.getElementById(id);function update(){const chosen=Object.fromEntries(ids.map(id=>[id,$(id).value]));for(const id of ['time','lights']){for(const o of $(id).options)o.disabled=!records.some(r=>r.device===$('device').value&&r.room===$('room').value&&r[id]===o.value&&(id!=='lights'||r.time===$('time').value));if($(id).selectedOptions[0].disabled)$(id).value=[...$(id).options].find(o=>!o.disabled).value;}const r=records.find(r=>ids.every(id=>r[id]===$(id).value));if(!r)return;for(const stage of ['before','after']){$(stage).src='atmosphere/'+r[stage];$(stage+'Link').href=$(stage).src;$(stage+'Meta').textContent='曝光 '+r[stage+'Exposure'].toFixed(3)+(stage==='after'?' · 测光 '+r.auto.filteredMeter.toFixed(3)+' · 已稳定':'');}$('pair').classList.toggle('mobile',r.device==='mobile');$('caption').textContent='共102组 / 204张实际画布。当前：'+$('room').selectedOptions[0].text+' / '+$('time').selectedOptions[0].text+' / '+$('lights').selectedOptions[0].text+'。点击图片查看原尺寸。';}for(const id of ids)$(id).addEventListener('change',update);update();</script></html>'''
(root/'docs/quality-report/atmosphere.html').write_text(page.replace('__RECORDS__',json.dumps(records,separators=(',',':'))),encoding='utf-8')
print('packaged',len(records),'comparisons')

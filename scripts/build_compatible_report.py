"""Build AUD-09 and motion evidence after the browser checks have completed."""
from pathlib import Path
from PIL import Image
import hashlib,json,html
ROOT=Path(__file__).resolve().parents[1]
TASK=ROOT/'work/p1-lighting-20261202'
OUT=ROOT/'docs/quality-report/p1-lighting-motion'
OUT.mkdir(parents=True,exist_ok=True)
def read(path):return json.loads((ROOT/path).read_text(encoding='utf-8'))
lighting=read('validation/compatible-lighting.json')
motion=read('validation/camera-motion.json')
rooms=read('validation/camera-room-motion.json')
ground=read('validation/camera-motion-ground.json')
transitions=read('validation/compatible-transitions.json')
pixels=read('validation/compatible-default-pixels.json')
for report in [lighting,motion,rooms,ground,transitions]:assert report['result']=='passed'
before=json.loads((TASK/'comparison/before/diagnosis.json').read_text())
after=json.loads((TASK/'comparison/after/diagnosis.json').read_text())
comparisons=[]
for old,new in zip(before,after):
    family=old['family'];assert family==new['family']
    record={'family':family,'label':{'a':'89A','b':'89B','c':'65C'}[family],'exposure':.85,'before':{k:old['broken'][k] for k in ['mean','dark']},'after':{k:new['broken'][k] for k in ['mean','dark']},'placeholderMaterialsBefore':sum(m['placeholder'] for row in old['textures'] for m in row['materials']),'placeholderMaterialsAfter':sum(m['placeholder'] for row in new['textures'] for m in row['materials'])}
    for stage in ['before','after']:
        Image.open(TASK/f'comparison/{stage}/{family}-broken.png').convert('RGB').save(OUT/f'{family}-{stage}.webp',quality=95,method=6)
    comparisons.append(record)
sequences=[]
choices=[('pc-b-walk-night-compatible','89B 夜晚 · 改门后的兼容照明'),('pc-a-walk-master-noon','89A 主卧 · 正午'),('pc-a-walk-bath-night','89A 卫生间 · 夜晚'),('pc-b-walk-kitchen-noon','89B 厨房 · 正午'),('mobile-c-walk-second-night','65C 次卧 · 夜晚（手机模拟）'),('mobile-a-walk-balcony-noon','89A 阳台 · 正午（手机模拟）'),('pc-a-orbit-noon','三维俯瞰 · 正午'),('mobile-b-community-night','小区总览 · 夜晚（手机模拟）')]
for name,label in choices:
    files=sorted((TASK/'motion').glob(name+'-*.webp'),key=lambda p:int(p.stem.rsplit('-',1)[-1]))
    assert files,name
    for source in files:(OUT/source.name).write_bytes(source.read_bytes())
    sequences.append({'name':name,'label':label,'frames':[p.name for p in files]})
summary={'lightingEnvironments':len(lighting['cases']),'lightingStates':sum(len(c['states']) for c in lighting['cases']),'motionCases':len(motion['cases']),'motionFrames':sum(c['frames'] for c in motion['cases']),'roomMotionCases':len(rooms['cases']),'roomMotionFrames':sum(c['frames'] for c in rooms['cases']),'groundDiagnosticFrames':sum(c['diagnosticFrames'] for c in ground['cases']),'groundLeaks':sum(c['depthLeaks'] for c in ground['cases']),'transitionFrames':sum(len(c['frames']) for c in transitions['cases']),'maxTransitionEVStep':max(c['maximumEVStep'] for c in transitions['cases']),'maxWalkReleaseMeanChange':max(c['maxReleaseMeanDelta'] for c in motion['cases']+rooms['cases'] if '-walk-' in c['id'])}
data={'baseline':'141c9eb','date':'2026-12-02','summary':summary,'comparisons':comparisons,'sequences':sequences,'defaultPixels':pixels,'motionSummary':[{k:c[k] for k in ['id','frames','maxReleaseMeanDelta','maxReleaseStep','walkDistance']} for c in motion['cases']+rooms['cases']]}
(OUT/'evidence.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
table=''.join(f"<tr><th>{c['label']}</th><td>{c['before']['mean']:.1f}</td><td>{c['after']['mean']:.1f}</td><td>{c['before']['dark']*100:.1f}% → {c['after']['dark']*100:.1f}%</td></tr>" for c in comparisons)
page='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>P1 照明修复与移动镜头复核</title>
<style>*{box-sizing:border-box}body{margin:0;background:#f4f3ee;color:#263b34;font:15px/1.8 system-ui,"Microsoft YaHei",sans-serif}main{max-width:1160px;margin:auto;padding:46px 22px 80px}a{color:#286856}header{border-bottom:1px solid #cad3ca;padding-bottom:25px}.eyebrow{font-size:12px;letter-spacing:.12em;color:#677c6b}h1{font-size:clamp(26px,4vw,42px);line-height:1.3;margin:12px 0 18px}h2{font-size:23px;margin:35px 0 12px}p{max-width:900px}.lead{font-size:18px}.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:25px 0}.stat{background:#fff;border:1px solid #d7ded5;padding:17px}.stat b{display:block;font-size:28px}.stat span{font-size:12px;color:#66796d}.card{background:#fff;border:1px solid #d5ded3;padding:20px;margin:18px 0}select,button,input{font:inherit}button,select{min-height:40px;padding:7px 12px;border:1px solid #aebfb1;background:#fff;color:#263b34;border-radius:4px}button[aria-pressed=true]{background:#315d4c;color:#fff}.controls{display:flex;gap:9px;flex-wrap:wrap;align-items:center;margin:12px 0}.compare{display:grid;grid-template-columns:1fr 1fr;gap:12px}figure{margin:0;min-width:0}figure img{display:block;width:100%;height:auto;background:#26332d}figcaption{font-size:13px;color:#607163;margin-top:6px}table{border-collapse:collapse;width:100%}td,th{padding:10px;text-align:left;border-bottom:1px solid #d6dfd4}.scroll{overflow:auto}.sequence{max-width:800px;margin:auto}.sequence img{image-rendering:auto}.sequence-controls{display:flex;gap:12px;align-items:center}.sequence-controls input{flex:1;min-width:0}.note{padding:15px 18px;border-left:3px solid #688a6b;background:#e9eee4}.links{font-size:13px}footer{margin-top:40px;color:#68796d;font-size:12px}@media(max-width:700px){main{padding:24px 14px 50px}.stats{grid-template-columns:1fr 1fr}.card{padding:13px}.compare{grid-template-columns:1fr}td,th{padding:8px;font-size:13px}}
</style><main><header><div class="eyebrow">2026-12-02 · MAIN 开发版 · 实际 WEBGL 证据</div><h1>P1 照明修复<br>与移动镜头复核</h1><p class="lead">AUD-09 已修复：改门、隐藏顶面或调整墙面材质后，室内保留可用照明。移动镜头专项在本轮覆盖的视角中，未复现可确认的亮闪或地面深度争夺。</p><p class="links"><a href="../../?decor=a">打开测试页</a> · <a href="../audit-20261202/#AUD-09">原审计与旧问题</a> · <a href="evidence.json">数据与覆盖明细</a></p></header>
<div class="stats"><div class="stat"><b>__STATES__</b><span>门 / 顶面 / 材质回退状态</span></div><div class="stat"><b>__MOTION__</b><span>移动与松手检查场景</span></div><div class="stat"><b>__FRAMES__</b><span>实际渲染采样帧</span></div><div class="stat"><b>0</b><span>144 个地面诊断视角穿出像素</span></div></div>
<h2>同机位、同曝光的修复对比</h2><p>三套户型均为家装 A、客厅、夜晚常亮。89A 切书房门，89B / 65C 切入户门；资源与反射完成后取样。两版使用同一机位、曝光 0.85 和固定天空时间，图片没有后期调亮。该固定曝光用于隔离光照差异，正常浏览仍为自动曝光。</p>
<div class="card"><div class="controls"><label for="family">户型</label><select id="family"><option value="a">89A</option><option value="b" selected>89B</option><option value="c">65C</option></select><span id="comparisonCaption"></span></div><div class="compare"><figure><img id="before" alt="修复前改门后的实际画面"><figcaption>修复前 · 改门后</figcaption></figure><figure><img id="after" alt="修复后改门后的实际画面"><figcaption>修复后 · 改门后</figcaption></figure></div></div>
<div class="scroll"><table><thead><tr><th>户型</th><th>修复前均亮 /255</th><th>修复后均亮 /255</th><th>暗区占比</th></tr></thead><tbody>__TABLE__</tbody></table></div><p class="links">均亮和暗区占比来自原始画布诊断，暗区阈值 12.75/255；它们不是物理照度或真实日照结论。</p>
<h2>移动镜头与松手选帧</h2><p>使用实际鼠标拖动、松开和键盘平移；覆盖室内、三维俯瞰、整栋和小区。逐房间补查 A 的 10 个、B 的 11 个、C 的 8 个真实房间，包含正午 / 夜晚、原图 / 镜像和桌面 / 手机视口。</p>
<div class="card"><div class="controls"><label for="sequence">机位</label><select id="sequence"></select></div><figure class="sequence"><img id="frame" alt="连续镜头检查中的实际渲染选帧"><figcaption id="frameCaption"></figcaption></figure><div class="sequence-controls"><button id="play">慢放选帧</button><input id="scrub" aria-label="选择采样帧" type="range" min="0" value="0"><output id="frameNumber"></output></div></div>
<p>选帧按“松手前、松手后第 1 / 2 / 4 / 9 / 22 帧、平移中、停止后”展示，慢放不代表实际帧率。三维视角保留控制器的正常阻尼运动。检查在测光后暂时固定曝光，以区分几何 / 渲染变化；自动曝光的真实过渡另有独立逐帧测试。</p>
<h2>修复与验证</h2><p>兼容贴图现在绑定到实际分房间材质，全部资源完成后才切换，过期请求不会覆盖新状态。回退保留 Cycles 天光 / 灯光的间接传输，直射光按当前门段遮挡，反射从当前场景生成；避免切回低亮度旧路径时大面积发黑。默认门态三套同机位画面逐像素保持一致，原模型、墙线、曝光范围、灯光倍率和离线烘焙数据保持。</p>
<ul><li>三户型、两镜像、四时段 7 种合法灯态，覆盖桌面、手机、WebKit 和缺扩展模拟。</li><li>慢加载与交错切换逐帧检查；夜晚常亮、家具显隐、缓存 / 已访问离线及原建筑快照回归。</li><li>地面四环境共 144 个诊断视角，未测到旧底板穿出；深度所有权与边界覆盖复核通过。</li><li>移动检查保存逐帧相机、光照、反射 revision、曝光和亮度，避免把正常镜头变化误报成闪烁。</li></ul>
<div class="note">回退仍是近似照明：门态改变和自定义材质不会在浏览器内重算完整多次反弹，隐藏顶面按查看辅助保留室内间接照明。此轮未覆盖无限相机路径、所有任意材质，也未进行物理手机 / 真机微信验收。夜间小区总览偏暗、横屏按钮遮挡和 65C 局部窄通道仍为独立 P2 待办。</div><footer>仅更新 main 测试页；正式 release 保持。测试数据见 evidence.json，原始逐帧记录在仓库 validation/。报告截图仅转换为 WebP 展示。</footer>
<script>const data=__DATA__;const $=id=>document.getElementById(id);function comparison(){const c=data.comparisons.find(x=>x.family===$('family').value);$('before').src=c.family+'-before.webp';$('after').src=c.family+'-after.webp';$('comparisonCaption').textContent=c.label+' · 夜晚常亮 · 曝光 '+c.exposure;}let timer=null;function stop(){clearInterval(timer);timer=null;$('play').textContent='慢放选帧';}for(const [i,s] of data.sequences.entries())$('sequence').add(new Option(s.label,i));function draw(){const s=data.sequences[Number($('sequence').value)],i=Number($('scrub').value);$('frame').src=s.frames[i];$('frameCaption').textContent=s.label;$('frameNumber').textContent=(i+1)+' / '+s.frames.length;}function sequence(){stop();$('scrub').max=data.sequences[Number($('sequence').value)].frames.length-1;$('scrub').value=0;draw();}$('family').onchange=comparison;$('sequence').onchange=sequence;$('scrub').oninput=()=>{stop();draw();};$('play').onclick=()=>{if(timer){stop();return;}$('play').textContent='暂停';timer=setInterval(()=>{const max=Number($('scrub').max);$('scrub').value=(Number($('scrub').value)+1)%(max+1);draw();},350);};comparison();sequence();</script></main></html>'''
page=page.replace('button,select{min-height','select{max-width:100%}button,select{min-height').replace('__STATES__',str(summary['lightingStates'])).replace('__MOTION__',str(summary['motionCases']+summary['roomMotionCases'])).replace('__FRAMES__',str(summary['motionFrames']+summary['roomMotionFrames'])).replace('__TABLE__',table).replace('__DATA__',json.dumps({'comparisons':comparisons,'sequences':sequences},ensure_ascii=False,separators=(',',':')))
(OUT/'index.html').write_text(page,encoding='utf-8',newline='\n')
manifest={p.name:{'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in OUT.iterdir() if p.is_file() and p.name!='manifest.json'}
(OUT/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8',newline='\n')
print(summary)

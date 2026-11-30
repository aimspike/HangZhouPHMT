"""Publish verified real-WebGL context views and same-camera balcony comparisons."""
from pathlib import Path
import hashlib
import json
import shutil

ROOT=Path(__file__).resolve().parents[1]
report=json.loads((ROOT/'validation/site-environment.json').read_text(encoding='utf-8'))
before=json.loads((ROOT/'validation/site-environment-before.json').read_text(encoding='utf-8'))
assert report['result']==before['result']=='passed'
out=ROOT/'docs/quality-report/site-environment'
out.mkdir(exist_ok=True)
items=[]
for case in report['cases']:
    if case['id'] not in ['pc','mobile']: continue
    for capture in case['captures']:
        src=ROOT/'work/site-environment/captures'/capture['file']
        assert src.read_bytes()[:4]==b'RIFF'
        shutil.copy2(src,out/src.name)
        scene='community' if '-community-' in capture['file'] else 'balcony'
        entry={'device':case['id'],'scene':scene,'time':capture['time'],'after':src.name}
        if scene=='balcony':
            old=next(c for c in before['captures'] if c['id']==case['id'] and c['time']==capture['time'])
            for key in ['camera','angles','fov','exposure','time']:
                assert old[key]==capture[key], (capture['file'],key,old[key],capture[key])
            name='before-'+src.name
            shutil.copy2(ROOT/'work/site-environment/before'/old['file'],out/name)
            entry['before']=name
        items.append(entry)
assets=[{'file':p.name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} for p in sorted(out.glob('*.webp'))]
manifest={'appHTMLSHA256':report['htmlSHA256'],'baselineHTMLSHA256':before['htmlSHA256'],'items':items,'assets':assets,'scope':'Actual WebGL screenshots; same-camera balcony pairs, unretouched brightness; animated clouds sampled at capture time'}
(out/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
html='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>小区、街道与天空远景 · 实际网页展示</title><style>
*{box-sizing:border-box}body{margin:0;background:#edf2ee;color:#203c33;font:15px/1.8 "Microsoft YaHei",sans-serif}main{max-width:1240px;margin:auto;padding:28px 20px}h1{font-size:27px;line-height:1.4}a{color:#26745d}header,p{max-width:960px}nav{display:flex;gap:12px;flex-wrap:wrap;margin:22px 0}label{display:flex;gap:8px;align-items:center}select,button{font:inherit;min-height:42px;border:1px solid #b6c8be;border-radius:5px;padding:4px 10px;background:white;color:#214736}#views{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr));gap:18px}figure{margin:0;background:white;padding:12px;border-radius:8px}figure img{display:block;width:100%;height:65vh;object-fit:contain;background:#dce5df}figcaption{margin-top:8px;font-size:14px}.note{font-size:13px;color:#536e61}section{margin:28px 0}table{border-collapse:collapse;width:100%;font-size:14px}td,th{padding:9px;border-bottom:1px solid #cddbd2;text-align:left}summary{cursor:pointer;min-height:44px}@media(max-width:600px){main{padding:18px 12px}h1{font-size:22px}figure img{height:auto;max-height:78vh}nav{gap:8px}label{font-size:13px}}
</style><main><header><a href="../?decor=a">返回看房</a><h1>小区、街道与天空远景</h1><p>四幢24层住宅、中央活动空间及周围道路进入三维环境；近景可产生视差，远景使用随时段变化的城市、山体与天空。图像来自实际网页WebGL画布。</p><p class="note">小区布局与层数参考2026-10-28官方竣工总平；间距、轮廓和立面概化。西侧公租房与邻近街区参考历史规划图；天空背景为依据资料生成的远景，非360°实拍。当前89-A楼号未确认，样片暂按3号楼西端，页面中可切换。</p></header>
<nav><label>设备<select id="device"><option value="pc">桌面</option><option value="mobile">手机模拟</option></select></label><label>场景<select id="scene"><option value="community">小区总览</option><option value="balcony">阳台看景 · 前后比较</option></select></label><label>时段<select id="time"><option value="noon">正午</option><option value="morning">清晨</option><option value="dusk">黄昏</option><option value="night">夜晚</option></select></label></nav><div id="views"></div>
<section><h2>如何查看</h2><p>打开网页点击“小区总览”；在设置的“楼层与透明楼栋”中切换所在楼栋，核对不同位置的窗外景观。“整栋建筑”、室内漫游和阳台看景继续可用。调整只在本次浏览中生效。</p><p class="note">阳台前后图使用相同相机、方向、FOV、时段及曝光，图片没有后期调亮。云层保持动态，截图时间不同。室内原固定漫反射、AO、曝光和太阳方向保留，不能用这些概化周边进行真实日照分析。</p></section>
<details><summary>资料来源与验证</summary><table><tr><th>资料</th><th>采用范围</th></tr><tr><td>G01 官方竣工总平</td><td>楼号、24层、相对布置、道路、附属用房与活动场地</td></tr><tr><td>N02 2022西侧公租房总平</td><td>西侧地块及邻近既有建筑方向；历史规划概化</td></tr><tr><td>P01 区位图</td><td>城市密度与山地方向的概化参考</td></tr><tr><td>E02 销售效果示意</td><td>立面分色、竖向线条与屋顶风格</td></tr></table><p>E01项目名称和E03面积/层数与本项目不符，未采用。手机、微信UA与Windows WebKit均为模拟，真机仍需验收。</p><p><a href="../library/phmt-drawings/">原始资料目录</a> · <a href="https://github.com/aimspike/HangZhouPHMT/blob/main/context/SITE_ENVIRONMENT.md">采用与精度说明</a> · <a href="site-environment/manifest.json">图像与应用哈希</a></p></details>
<script>const items=__ITEMS__,$=id=>document.getElementById(id);function update(){const x=items.find(x=>x.device===$('device').value&&x.scene===$('scene').value&&x.time===$('time').value);$('views').replaceChildren();for(const [key,label]of x.before?[['before','原程序化环境'],['after','资料整合后的环境']]:[['after','资料整合后 · 小区总览']]){const f=document.createElement('figure'),i=document.createElement('img'),c=document.createElement('figcaption');i.src='site-environment/'+x[key];i.alt=label;i.loading='eager';c.textContent=label+' · '+$('device').selectedOptions[0].text+' · '+$('time').selectedOptions[0].text;f.append(i,c);$('views').append(f)}}document.querySelectorAll('select').forEach(e=>e.addEventListener('change',update));update();</script></main></html>'''
html=html.replace('__ITEMS__',json.dumps(items,ensure_ascii=False))
html=html.replace('href="../?decor=a"','href="../?decor=a"').replace('href="../library/phmt-drawings/"','href="../library/phmt-drawings/"')
# The report lives directly in quality-report; the viewer and library are one level up.
(ROOT/'docs/quality-report/environment.html').write_text(html,encoding='utf-8',newline='\n')
print(f'Wrote environment report: {len(items)} selections / {len(assets)} actual WebGL images')

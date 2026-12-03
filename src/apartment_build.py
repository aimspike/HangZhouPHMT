from lighting_package import validate_quality, authoring, EAST_FIELDS, hydrate_standalone
"""Build standalone B/C documents from the common application template."""
from pathlib import Path
import json,re,hashlib,sys
from wall_junctions import junction_fills
from building_envelope import profile as envelope_profile
from split_resources import publish
ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256((ROOT/p).read_text(encoding='utf-8').encode()).hexdigest()
def assign(html,name,value):
    encoded=json.dumps(value,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    output,n=re.subn(r'window\.'+name+r'=.*?;</script>',lambda m:'window.'+name+'='+encoded+';</script>',html,count=1,flags=re.S)
    if n!=1:raise RuntimeError('Missing application data '+name)
    return output
def floor_svg(config,layout):
    ox,oz=config['offset'];w,d=config['width'],config['depth'];elements=[]
    def line(a,b,color,width):elements.append(f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" fill="none" stroke="{color}" stroke-width="{width}"/>')
    for wall in layout['walls']:
        a,b=wall['a'],wall['b'];axis=0 if a[1]==b[1] else 1;previous=0
        for op in sorted(wall.get('openings',[]),key=lambda o:o['a']):
            p=a.copy();q=a.copy();p[axis]+=previous;q[axis]+=op['a'];line(p,q,'#34443e',wall['t']);p[axis]=a[axis]+op['a'];q[axis]=a[axis]+op['b'];line(p,q,'#5b9fa8' if op['kind'] in ['window','sliding'] else '#b69a64',.025);previous=op['b']
        p=a.copy();p[axis]+=previous;line(p,b,'#34443e',wall['t'])
    # Original solid-black patches are structural candidates, not a structural
    # assessment. Clip them to current solid wall intervals and keep openings.
    marker_count=0
    for section in layout.get('bearing',[]):
        along=section['a'][1]==section['b'][1];axis=0 if along else 1;cross=1-axis
        slo,shi=sorted([section['a'][axis],section['b'][axis]]);fixed=section['a'][cross]
        for wall in layout['walls']:
            if (wall['a'][1]==wall['b'][1])!=along:continue
            low=max(fixed-section['t']/2,wall['a'][cross]-wall['t']/2);high=min(fixed+section['t']/2,wall['a'][cross]+wall['t']/2)
            if high-low<.002:continue
            previous=0;end=wall['b'][axis]-wall['a'][axis]
            for op in sorted(wall.get('openings',[]),key=lambda o:o['a'])+[{'a':end,'b':end}]:
                start=max(slo,wall['a'][axis]+previous);stop=min(shi,wall['a'][axis]+op['a']);previous=op['b']
                if stop-start<.002:continue
                x,y=(start,low) if along else (low,start);width,height=(stop-start,high-low) if along else (high-low,stop-start)
                elements.append(f'<rect data-source-black="unconfirmed" x="{x}" y="{y}" width="{width}" height="{height}" fill="#a75041"/>');marker_count+=1
    for r in config['rooms']:elements.append(f'<text x="{r["x"]+r["w"]/2}" y="{r["z"]+r["d"]/2}" text-anchor="middle" font-size=".18" fill="#34443e">{r["name"]}</text>')
    elements.append(f'<text x="{ox}" y="{oz-.40}" font-size=".25">{config["label"]} · W01 {layout["sourcePage"]}页 / 2025窗改</text>')
    elements.append(f'<text x="{ox}" y="{oz+d+.50}" font-size=".15">图面估算，非施工图；平台/阳台不封窗，卧室900mm内衬墙保留。</text>')
    elements.append(f'<text x="{ox}" y="{oz+d+.73}" font-size=".15" fill="#974737">红色：原图实黑区域 · 结构待核，不能据此拆墙。</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{ox-.6} {oz-.8} {w+1.2} {d+1.6}" role="img" aria-label="{config["label"]}户型图"><rect x="{ox-.6}" y="{oz-.8}" width="{w+1.2}" height="{d+1.6}" fill="#f6f5ed"/>'+''.join(elements)+'</svg>'
def write_variants(base,preview=False):
    for family in ['b','c']:
        folder=ROOT/f'src/apartments/{family}';config=json.loads((folder/'apartment.json').read_text(encoding='utf-8'));layout=json.loads((folder/'plan-layout.json').read_text(encoding='utf-8'))
        baked=json.loads((folder/'baked-lighting.json').read_text(encoding='utf-8')) if (folder/'baked-lighting.json').exists() else {'maps':[]}
        east=json.loads((folder/'baked-east-solar.json').read_text(encoding='utf-8')) if (folder/'baked-east-solar.json').exists() else {'maps':[]}
        sf=ROOT/f'assets/static-bake-{family}/static-lighting.json';static=json.loads(sf.read_text()) if sf.exists() else None
        if not preview:
            manifest=json.loads((folder/'bake-manifest.json').read_text())
            for file,expected in manifest['hashes'].items():
                if sha(file)!=expected:raise RuntimeError(f'{family} lighting is stale: {file}')
            if not baked['maps'] or not east['maps'] or not static:raise RuntimeError(f'{family} lighting missing')
            for file,expected in static['inputHashes'].items():
                if sha(file)!=expected:raise RuntimeError(f'{family} static bake is stale: {file}')
            for key,path in [('scriptSha256','scripts/bake_static_cycles.py'),('authoringScriptSha256',authoring(static,'scripts/bake_apartment_cycles.py'))]:
                if static[key]!=sha(path):raise RuntimeError(f'{family} static authoring is stale')
            other=json.loads((ROOT/f'assets/static-bake-{family}-east/static-lighting.json').read_text())
            for file,expected in other['inputHashes'].items():
                if sha(file)!=expected:raise RuntimeError(f'{family} mirrored static bake is stale: {file}')
            validate_quality(other)
            if other['authoringScriptSha256']!=sha(authoring(other,'scripts/bake_apartment_cycles.py')):raise RuntimeError(f'{family} east authoring is stale')
            for key in ['rects','charts','atlasSize','doorReference']+(['mobileCharts','mobileRects','mobileAtlasSize'] if static.get('qualityBake') else []):
                if static[key]!=other[key]:raise RuntimeError(f'{family} east/west chart mismatch')
            static['east']={'layouts':{name:{key:value for key,value in v.items() if key in EAST_FIELDS} for name,v in other['layouts'].items()}}
        if preview:static=None
        if preview and '--geometry-preview' in sys.argv:baked={'maps':[]}
        if preview:
            for m in baked['maps']:
                m.setdefault('sunImage',m['image']);m.setdefault('sunBounceImage',m['image'])
        html=base
        for name,data in [('HOUSE_APARTMENT',config),('HOUSE_PLAN_LAYOUT',layout),('HOUSE_WALL_JUNCTIONS',junction_fills(layout)),('HOUSE_BAKED_LIGHTING',baked),('HOUSE_EAST_SOLAR',east),('HOUSE_STATIC_LIGHTING',static)]:html=assign(html,name,data)
        environment=json.loads((ROOT/'src/site-environment.json').read_text(encoding='utf-8'))
        environment['residenceEnvelopes']={f:envelope_profile(f) for f in ['b','c']}
        envelope=envelope_profile(family)
        environment.update(middleApartment=True,hostEnvelope=envelope,genericFootprint=environment['footprint'],genericFootprintCentre=environment['footprintCentre'],apartmentCentre=envelope['activeCentre'],footprintCentre=envelope['centre'],footprint=envelope['footprint'],locationConfirmed=False)
        html=assign(html,'HOUSE_SITE_ENVIRONMENT',environment)
        html=html.replace((ROOT/'plans/restored-floor-plan.svg').read_text(encoding='utf-8'),floor_svg(config,layout))
        html=html.replace('89-A',config['label']).replace('6.20 × 12.50 m',f'{config["width"]:.2f} × {config["depth"]:.2f} m')
        html=html.replace('restore(payload){if(typeof payload.controls?', 'restore(payload){if(apartment)return;if(typeof payload.controls?')
        destination=ROOT/f'work/apartment-preview/{family}' if preview else ROOT/f'docs/apartments/{family}';destination.mkdir(parents=True,exist_ok=True)
        if '--standalone' in sys.argv:(ROOT/f'work/resource-build/{family}-standalone.html').write_text(hydrate_standalone(html),encoding='utf-8')
        (destination/'index.html').write_text(html if preview else publish(html,family),encoding='utf-8',newline='\n');(destination/'plans').mkdir(exist_ok=True);(destination/'plans/restored-floor-plan.svg').write_text(floor_svg(config,layout),encoding='utf-8')
        print(f'Built {family} ({(destination/"index.html").stat().st_size:,} byte shell)'+(' preview' if preview else ''))

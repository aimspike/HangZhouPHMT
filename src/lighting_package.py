"""Validate optional authored quality profiles without weakening v1 hashes."""
from pathlib import Path
import hashlib,json,re,base64
ROOT=Path(__file__).resolve().parents[1]
def validate_quality(data):
    quality=data.get('qualityBake')
    if not quality:return False
    assert quality['version']==2
    assert quality['authoringPath']=='scripts/bake_quality_lighting.py'
    assert quality['profilePath']=='scripts/lighting-quality-profile.json'
    for name,key in [('authoringPath','authoringSha256'),('profilePath','profileSha256')]:
        actual=hashlib.sha256((ROOT/quality[name]).read_text(encoding='utf-8').encode()).hexdigest()
        if actual!=quality[key]:raise RuntimeError('Quality bake authoring is stale: '+quality[name])
    if data.get('imageStorage')=='external-png-v1':
        if quality.get('formatterPath')!='scripts/finalize_quality_packages.py':raise RuntimeError('Unknown quality formatter')
        actual=hashlib.sha256((ROOT/quality['formatterPath']).read_text(encoding='utf-8').encode()).hexdigest()
        if actual!=quality.get('formatterSha256'):raise RuntimeError('Quality formatter is stale')
    if quality['profile']!=json.loads((ROOT/quality['profilePath']).read_text(encoding='utf-8')):raise RuntimeError('Quality profile payload mismatch')
    p=quality['profile']
    for field,expected in [('atlasSize',p['atlasSize']),('mobileAtlasSize',p['mobileAtlasSize']),('samples',p['atlasSamples']),('furnitureSamples',p['furnitureSamples']),('aoSamples',p['aoSamples']),('bounces',p['diffuseBounces'])]:
        if data[field]!=expected:raise RuntimeError('Quality bake parameter mismatch: '+field)
    return True

def authoring(data,default):
    return data['qualityBake']['authoringPath'] if validate_quality(data) else default

EAST_FIELDS=['atlas','vertices','mobileVertices','reflections','mobileAtlas','mobileReflections']

def png_bytes(marker):
    if not marker.startswith('$png:'):raise ValueError('Unknown canonical PNG reference')
    path=(ROOT/marker[5:]).resolve()
    if not path.is_relative_to((ROOT/'assets').resolve()) or path.suffix!='.png':raise ValueError('Invalid canonical PNG path')
    value=path.read_bytes()
    if not value.startswith(b'\x89PNG\r\n\x1a\n'):raise ValueError('Invalid canonical PNG data')
    return value

def hydrate_standalone(html):
    return re.sub(r'"(\$png:assets/[a-zA-Z0-9_./-]+\.png)"',lambda m:'"data:image/png;base64,'+base64.b64encode(png_bytes(m[1])).decode()+'"',html)

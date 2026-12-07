from pathlib import Path
import hashlib,json,subprocess,zipfile
from PIL import Image,ImageDraw
try:import pymupdf as fitz
except ImportError:
    import sys;sys.path.insert(0,'C:/PHMT/work/privacy-runtime');import pymupdf as fitz
ROOT=Path(__file__).resolve().parents[1];LIB=ROOT/'references/phmt/standard-floor-cad-20261207';PUBLIC=ROOT/'docs/library/standard-floor-cad-20261207'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    hashes=json.loads((LIB/'assets.sha256.json').read_text(encoding='utf8'));m=json.loads((LIB/'manifest.json').read_text(encoding='utf8'))
    for n,h in hashes.items():assert sha(LIB/n)==h and (LIB/n).read_bytes()==(PUBLIC/n).read_bytes(),n
    assert not list(LIB.rglob('*.dwg')) and not list(PUBLIC.rglob('*.dwg'))
    with zipfile.ZipFile(LIB/'review.zip') as z:
        assert z.testzip() is None and len(z.namelist())==len(hashes)+1
        for n in z.namelist():
            assert '.local/' not in n and '/work/' not in n and not n.endswith('.dwg')
            assert z.read(n)==(LIB/n.split('/',1)[1]).read_bytes(),n
    for p in m['drawings']:
        with Image.open(LIB/'drawings'/f'{p["code"]}.png') as im:assert im.size==(1600,1100)
    d=fitz.open(LIB/'review.pdf');assert len(d)==11
    w=ROOT/'work/standard-plan-20261207/pdf-review';w.mkdir(parents=True,exist_ok=True)
    contact=Image.new('RGB',(1200,2700),'#dce3e7');draw=ImageDraw.Draw(contact);texts=[]
    for i,p in enumerate(d):
        assert len(p.get_images())==0,'PDF contains rasterized drawing'
        assert 1185<p.rect.width<1195 and 837<p.rect.height<846
        txt=p.get_text();texts.append(txt)
        if i:assert m['drawings'][i-1]['code'] in txt
        assert '标准层' in txt or '建筑平面' in txt
        pix=p.get_pixmap(matrix=fitz.Matrix(1,1));pix.save(w/f'page-{i+1:02d}.png')
        im=Image.open(w/f'page-{i+1:02d}.png');im.thumbnail((590,420));contact.paste(im,((i%2)*600+5,(i//2)*450+24));draw.text(((i%2)*600+8,(i//2)*450+5),f'Page {i+1}',fill='black')
    contact.save(w/'all-pages.jpg')
    # Preserve the adopted older atlas drawings exactly during inventory refresh.
    old_changed=subprocess.check_output(['git','diff','--name-only','HEAD','--','references/phmt/current-atlas-20261202/drawings','references/phmt/current-atlas-20261202/cad','references/phmt/current-atlas-20261202/current-atlas.pdf','src','docs/index.html','docs/runtime'],cwd=ROOT,text=True).strip()
    assert not old_changed,old_changed
    out=dict(date='2026-12-07',hashedContentFiles=len(hashes),packageFiles=len(hashes)+2,zipMembers=len(hashes)+1,zipBytes=(LIB/'review.zip').stat().st_size,publicCopyExact=True,originalDwgPublished=False,reviewPdfPages=11,reviewPdfRasterImages=0,pdfTextChineseAndDrawingNumbersVerified=True,renderedPdfPages=11,pdfRenderReview='work/standard-plan-20261207/pdf-review/all-pages.jpg',pngReviewPlates=10,pngSize=[1600,1100],oldAtlasDrawingsCadPdfChanged=False,applicationOrRuntimeChanged=False)
    (ROOT/'validation/standard-floor-package.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf8',newline='\n');print(json.dumps(out,ensure_ascii=False))
if __name__=='__main__':main()

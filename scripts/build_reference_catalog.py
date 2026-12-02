"""Build the archived PHMT catalog, bookmarked PDF, ZIP and Pages copy.

Originals and source metadata live in references/phmt/drawings. No network
access is needed. Requires Pillow, reportlab, pypdf, Poppler and a CJK font.
"""
import csv
import hashlib
import html
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import zipfile
from link_current_atlas import md as current_atlas_readme
from refresh_plan_review_navigation import audit_readme

from PIL import Image
from pypdf import PdfReader
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / 'references/phmt/drawings'
PUBLIC = ROOT / 'docs/library/phmt-drawings'
WORK = ROOT / 'work/reference-catalog'
LABELS = {'official': '官方文件', 'huxing': '销售户型图',
          'planning': '早期小区规划', 'effect': '销售示意图',
          'photo': '沙盘与施工照片', 'neighbor': '西侧公租房对照'}


def write_text(path, text):
    path.write_text(text, encoding='utf-8', newline='\n')


def source_pages(item):
    return item.get('page_previews', [item['preview']])


def build_previews(items):
    WORK.mkdir(parents=True, exist_ok=True)
    for item in items:
        previews = []
        if 'pages' in item:
            assert len(PdfReader(LIB / item['file']).pages) == item['pages']
            for page in range(1, item['pages'] + 1):
                prefix = WORK / f"{item['id']}-{page}"
                subprocess.run(['pdftoppm', '-f', str(page), '-l', str(page),
                                '-scale-to', '2000', '-singlefile', '-png',
                                str(LIB / item['file']), str(prefix)], check=True,
                               stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
                previews.append(prefix.with_suffix('.png'))
        else:
            previews.append(LIB / item['file'])
        item['page_previews'] = []
        for index, source in enumerate(previews, 1):
            suffix = '-redacted' if item.get('privacy') else ''
            dest = f"previews/{item['id']}-{index}{suffix}.webp"
            with Image.open(source) as image:
                image = image.convert('RGB')
                image.thumbnail((1400, 1400))
                image.save(LIB / dest, 'WEBP', quality=88, method=6)
            item['page_previews'].append(dest)
        item['preview'] = item['page_previews'][0]


def build_pdf(data):
    font_path = Path(os.environ.get('HOUSE_FONT', 'C:/Windows/Fonts/msyh.ttc'))
    pdfmetrics.registerFont(TTFont('CatalogCN', str(font_path)))
    width, height = 842, 595
    document = canvas.Canvas(str(LIB / 'catalog-redacted.pdf'), pagesize=(width, height),
                             pageCompression=1, invariant=1)
    document.setTitle('璞荟铭庭建筑与户型资料册 / 2026-11-30')
    document.setAuthor('HangZhouPHMT / 来源见各页与资料清单')

    def text(value, x, y, size=10, color='#284550', max_width=770):
        document.setFont('CatalogCN', size)
        document.setFillColor(color)
        line = ''
        for char in value:
            if pdfmetrics.stringWidth(line + char, 'CatalogCN', size) > max_width:
                document.drawString(x, y, line)
                y -= size * 1.55
                line = char
            else:
                line += char
        if line:
            document.drawString(x, y, line)
        return y - size * 1.55

    def footer(number):
        document.setStrokeColorRGB(.8, .85, .87)
        document.line(32, 33, 810, 33)
        text('璞荟铭庭 · 建筑与户型资料册 · 2026-11-30', 32, 17, 8)
        text(str(number), 790, 17, 8)

    document.bookmarkPage('cover')
    document.addOutlineEntry('封面', 'cover')
    document.setFillColor('#163f48')
    document.rect(0, 0, width, height, fill=1, stroke=0)
    text('PHMT / REFERENCE LIBRARY', 45, 530, 12, '#c9e5e7')
    text('璞荟铭庭', 45, 444, 40, '#ffffff')
    text('建筑与户型资料册', 45, 384, 28, '#ffffff')
    text('19份资料 · 6类归档 · 24页合订册 · 隐私复核版', 47, 321, 16, '#e4efef')
    text('官方文件 / A、B、C户型 / 早期规划 / 销售示意 / 沙盘与施工 / 西侧公租房对照',
         47, 253, 12, '#ffffff')
    text('G01/G04仅提供真实删除个人字段后的公开副本；其余资料保留来源与水印。', 47, 210, 12, '#d9e8e9')
    text('早期合同原照已移出公开库；早期方案、销售图与竣工总图分别标注。', 47, 175, 12, '#d9e8e9')
    text('采集 2026-11-26  /  全部入库 2026-11-30', 47, 64, 11, '#d9e8e9')
    document.showPage()

    document.bookmarkPage('contents')
    document.addOutlineEntry('资料目录', 'contents')
    text('资料目录', 32, 560, 23)
    text('点击条目或使用书签跳转；页码对应本册，原始PDF页数单独记录。', 32, 530, 10)
    for index, item in enumerate(data['items']):
        y = 499 - index * 22
        text(item['id'] + '  ' + item['title'], 36, y, 10.5, max_width=545)
        text(LABELS[item['category']], 600, y, 9)
        pages = item['booklet_pages']
        text(str(pages[0]) if len(pages) == 1 else f'{pages[0]}-{pages[-1]}', 770, y, 10)
        document.linkRect('', item['id'], (32, y - 6, 807, y + 14), relative=0, thickness=0)
    footer(2)
    document.showPage()
    previous_category = None
    for item in data['items']:
        for index, preview in enumerate(source_pages(item)):
            if index == 0:
                if previous_category != item['category']:
                    key = 'category-' + item['category']
                    document.bookmarkPage(key)
                    document.addOutlineEntry(LABELS[item['category']], key)
                    previous_category = item['category']
                document.bookmarkPage(item['id'])
                document.addOutlineEntry(item['id'] + ' ' + item['title'], item['id'], level=1)
            text(item['id'] + '  ' + item['title'] +
                 (f' / 第{index+1}页' if item.get('pages', 1) > 1 else ''), 32, 561, 17)
            text(LABELS[item['category']] + ' | ' + item['publisher'] + ' | ' + item['published'],
                 32, 537, 9, '#657a84')
            image_path = LIB / preview
            with Image.open(image_path) as image:
                w, h = image.size
                scale = min(535 / w, 430 / h)
                # JPEG is embedded directly; PNG/WebP previews use compact JPEG
                # only inside this derivative PDF. Originals are never rewritten.
                if 'width' in item:
                    reader = ImageReader(str(LIB / item['file']))
                else:
                    buffer = io.BytesIO()
                    image.convert('RGB').save(buffer, format='JPEG', quality=92)
                    buffer.seek(0)
                    reader = ImageReader(buffer)
                document.drawImage(reader, 32 + (535 - w * scale) / 2,
                                   67 + (430 - h * scale) / 2, width=w * scale, height=h * scale)
            y = text('资料说明', 594, 491, 12)
            y = text(item['notes'], 594, y - 8, 10, max_width=210)
            y = text(item['quality'], 594, y - 16, 9, '#657a84', max_width=210)
            y = text('来源：' + item['publisher'], 594, y - 14, 9, max_width=210)
            y = text('采集：' + item['accessed'], 594, y - 6, 9, max_width=210)
            y = text('原件：' + Path(item['file']).name, 594, y - 12, 8, max_width=210)
            link_y = max(74, y - 12)
            text('打开在线来源页', 594, link_y, 10, '#006a72')
            document.linkURL(item['source_url'], (590, link_y - 4, 790, link_y + 14), relative=0)
            text('返回资料目录', 594, link_y - 25, 10, '#006a72')
            document.linkRect('', 'contents', (590, link_y - 29, 790, link_y - 11), relative=0, thickness=0)
            footer(item['booklet_pages'][index])
            document.showPage()
    document.bookmarkPage('leads')
    document.addOutlineEntry('补充线索与后续归档', 'leads')
    text('补充线索与后续归档', 32, 558, 22)
    y = 517
    for lead in data['leads']:
        y = text(lead['id'] + ' · ' + lead['title'], 32, y, 12)
        y = text(lead['status'] + '。' + lead['use'], 32, y - 3, 10, max_width=765) - 15
    footer(24)
    document.save()
    assert len(PdfReader(LIB / 'catalog-redacted.pdf').pages) == 24


def build():
    blocked = json.loads((ROOT / 'scripts/privacy-blocked-paths.json').read_text(encoding='utf-8'))['paths']
    for name in blocked:
        if (ROOT / name).exists():
            raise ValueError('Privacy-blocked legacy source exists; do not publish: ' + name)
    data = json.loads((LIB / 'manifest.json').read_text(encoding='utf-8'))
    items = data['items']
    assert len(items) == 19
    page = 3
    for item in items:
        original = LIB / item['file']
        assert hashlib.sha256(original.read_bytes()).hexdigest() == item['sha256'], original
        item['booklet_pages'] = list(range(page, page + item.get('pages', 1)))
        page += item.get('pages', 1)
    assert page == 24
    build_previews(items)
    write_text(LIB / 'manifest.json', json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    build_pdf(data)
    esc = html.escape
    cards, rows = [], []
    for item in items:
        pages = item['booklet_pages']
        page_label = str(pages[0]) if len(pages) == 1 else f'{pages[0]}-{pages[-1]}'
        spec = f"{item['pages']}页PDF" if 'pages' in item else f"{item['width']} × {item['height']}像素"
        cards.append(f'''<article class="card" id="{item['id']}" data-category="{item['category']}">
<a class="picture" href="{esc(item['file'])}" target="_blank" rel="noopener"><img src="{esc(item['preview'])}" alt="{esc(item['title'])}"></a>
<div class="card-body"><div class="eyebrow">{item['id']} · {LABELS[item['category']]} · {spec}</div><h2>{esc(item['title'])}</h2>
<p class="meta">{esc(item['publisher'])}<br>{esc(item['published'])}</p><p>{esc(item['notes'])}</p><p class="meta">{esc(item['quality'])}<br>资料册第{page_label}页 · 已入库</p>
<div class="links"><a href="{esc(item['file'])}" target="_blank" rel="noopener">打开资料 ↗</a><a href="catalog-redacted.pdf#page={pages[0]}" target="_blank" rel="noopener">册内定位 ↗</a><a href="{esc(item['source_url'])}" target="_blank" rel="noopener">来源页 ↗</a></div></div></article>''')
        rows.append(f'<tr><td><a href="#{item["id"]}" data-jump>{item["id"]}</a></td><td>{esc(item["title"])}</td><td>{LABELS[item["category"]]}</td><td><a href="catalog-redacted.pdf#page={pages[0]}">{page_label}</a></td></tr>')
    filters = '<button data-filter="all" aria-pressed="true">全部 19</button>' + ''.join(
        f'<button data-filter="{key}" aria-pressed="false">{label} {sum(i["category"]==key for i in items)}</button>' for key, label in LABELS.items())
    leads = ''.join(f'<div class="lead"><b>{lead["id"]} · {esc(lead["title"])}</b><p>{esc(lead["status"])}</p><p>{esc(lead["use"])}</p><a href="{esc(lead["url"])}" target="_blank" rel="noopener">查看来源 ↗</a>' + (f' · <a href="{esc(lead["archived_url"])}">已归档专题 ↗</a>' if lead.get('archived_url') else '') + '</div>' for lead in data['leads'])
    template = (ROOT / 'scripts/reference_catalog.template.html').read_text(encoding='utf-8')
    for key, value in {'FILTERS': filters, 'CARDS': '\n'.join(cards), 'ROWS': '\n'.join(rows), 'LEADS': leads}.items():
        template = template.replace('@@' + key + '@@', value)
    write_text(LIB / 'index.html', template)
    with (LIB / 'sources.csv').open('w', newline='', encoding='utf-8-sig') as output:
        columns = ['id', 'title', 'category', 'booklet_pages', 'file', 'publisher', 'published',
                   'accessed', 'cataloged', 'source_url', 'image_url', 'source_level', 'quality',
                   'notes', 'bytes', 'sha256']
        writer = csv.DictWriter(output, fieldnames=columns, extrasaction='ignore', lineterminator='\n')
        writer.writeheader()
        writer.writerows(items)
    lines = ['# 璞荟铭庭建筑与户型资料目录', '',
             '[图文目录](index.html) · [24页脱敏合订册](catalog-redacted.pdf) · [公开资料与目录ZIP](phmt-drawings-redacted.zip) · [CSV目录](sources.csv) · [详细来源及SHA256](manifest.json)', '',
             '**新增：[全户型与窗改整理图册](../floor-plans/README.md)**：A/B/C统一命名、原窗/公示/封窗范围与镜像对照。', '',
             '**采集：2026-11-26；入库及隐私复核：2026-11-30。** 共19份公开资料（G01/G04为脱敏副本），4份PDF共6页、15张图片；保留G/H/P/E/R/N编号。', '',
             'G01为官方盖章竣工总平（1:500）；H01-H03为A89/B89/C65销售户型；P03为早期小区总平；E02为楼栋与户型分布示意。', '',
             '**新增：[客厅落地窗与外立面优化变更专题](../window-change-2025/README.md)**，含2025年完整15页方案、公示和配套附件、45页专题册；2026年相关封窗事项独立标注，不计入本目录原19份资料。', '']
    for category, label in LABELS.items():
        lines += ['## ' + label, '', '| 编号 | 内容与原件 | 来源及资料日期 | 册内页码 |', '| --- | --- | --- | --- |']
        for item in items:
            if item['category'] != category:
                continue
            pages = item['booklet_pages']
            page_label = str(pages[0]) if len(pages) == 1 else f'{pages[0]}-{pages[-1]}'
            lines.append(f"| {item['id']} | [{item['title']}]({item['file']}) | [{item['publisher']}]({item['source_url']})；{item['published']} | [{page_label}](catalog-redacted.pdf#page={pages[0]}) |")
        lines.append('')
    lines += ['## 来源、版本与使用范围', ''] + ['- ' + note for note in data['notes']] + [
        '- R01为售楼沙盘照片，R02为施工阶段照片，拍摄日期未标；均不代表当前建成现状。',
        '- 每份原件的来源页、图片/附件URL、采集日、尺寸/页数与SHA256保存在manifest.json。',
        '- 合订册和缩略图为阅览衍生文件；图纸量读请打开原件。版权归原权利人。', '', '## 补充线索与后续归档', '',
        '以下为2026-11-26保留的入口；L03于2026-11-30补齐到独立专题，其余缺件按当前状态说明。专题不计入原19份资料；访问权限和页面内容可能变化。', '']
    lines += [f"- **{lead['id']} [{lead['title']}]({lead['url']})**：{lead['status']}。{lead['use']}" for lead in data['leads']]
    lines[2:2] = ['**当前重绘：[2025落地窗全房间图册](../room-plans-2025/README.md)**：仅2025外窗方案，A/B/C全套及31个房间图；生活阳台、设备平台暂不封窗。', '']
    write_text(LIB / 'README.md', current_atlas_readme(audit_readme('\n'.join(lines) + '\n')))
    package_files = ['README.md', 'manifest.json', 'sources.csv', 'index.html', 'catalog-redacted.pdf']
    package_files += [item['file'] for item in items]
    package_files += [p for item in items for p in source_pages(item)]
    with zipfile.ZipFile(LIB / 'phmt-drawings-redacted.zip', 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as output:
        for name in package_files:
            info = zipfile.ZipInfo('phmt-drawings/' + name, date_time=(2026, 11, 30, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            output.writestr(info, (LIB / name).read_bytes())
    public_files = package_files + ['phmt-drawings-redacted.zip']
    for name in public_files:
        destination = PUBLIC / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(LIB / name, destination)
    hashes = {name: hashlib.sha256((PUBLIC / name).read_bytes()).hexdigest() for name in public_files}
    write_text(PUBLIC / 'assets.sha256.json', json.dumps(hashes, indent=2) + '\n')
    print(json.dumps({'originals': len(items), 'booklet_pages': 24,
                      'booklet_bytes': (LIB / 'catalog-redacted.pdf').stat().st_size,
                      'zip_bytes': (LIB / 'phmt-drawings-redacted.zip').stat().st_size,
                      'public_files': len(public_files)}, indent=2))


if __name__ == '__main__':
    build()

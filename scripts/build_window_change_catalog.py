"""Build the reviewed PHMT window-change dossier from public, privacy-safe files.

Downloaded originals and OCR stay outside this builder in ignored local storage.
The public manifest is the source for page locators, provenance and all outputs.
"""
import csv
import hashlib
import html
import io
import json
from pathlib import Path
import shutil
import subprocess
import zipfile
from link_current_atlas import md as current_atlas_readme
from refresh_plan_review_navigation import audit_readme

from PIL import Image
from pypdf import PdfReader, PdfWriter
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[1]
LIB = ROOT / 'references/phmt/window-change-2025'
PUBLIC = ROOT / 'docs/library/window-change-2025'
WORK = ROOT / 'work/window-change-20261130/build'
BOOK = 'window-change-dossier.pdf'
ZIP = 'window-change-reviewed.zip'
LABELS = {'core': '2025公示与变更方案', 'process': '征询与公证配套', 'related': '2026相关封窗事项'}


def write(path, value):
    path.write_text(value, encoding='utf-8', newline='\n')


def build_previews(data):
    WORK.mkdir(parents=True, exist_ok=True)
    (LIB / 'previews').mkdir(exist_ok=True)
    booklet_page = 5
    for item in data['items']:
        item['booklet_pages'] = list(range(booklet_page, booklet_page + item['pages']))
        booklet_page += item['pages']
        item['previews'] = []
        number = 0
        for source in item['files']:
            file = LIB / source['file']
            assert file.is_file() and file.stat().st_size == source['bytes']
            assert hashlib.sha256(file.read_bytes()).hexdigest() == source['sha256']
            source['preview_pages'] = []
            count = source.get('pages', 1)
            if file.suffix == '.pdf':
                assert len(PdfReader(file).pages) == count
            for page in range(1, count + 1):
                number += 1
                if file.suffix == '.pdf':
                    prefix = WORK / f"{item['id']}-{number:02}"
                    subprocess.run(['pdftoppm', '-f', str(page), '-l', str(page),
                                    '-scale-to', '1800', '-singlefile', '-png',
                                    str(file), str(prefix)], check=True,
                                   stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
                    image_path = prefix.with_suffix('.png')
                else:
                    image_path = file
                dest = f"previews/{item['id']}-{number:02}.webp"
                with Image.open(image_path) as image:
                    image = image.convert('RGB')
                    image.thumbnail((1500, 1500))
                    image.save(LIB / dest, 'WEBP', quality=90, method=6)
                preview = {'file': dest, 'source_file': source['file'], 'source_page': page,
                           'item_page': number, 'booklet_page': item['booklet_pages'][number - 1]}
                item['previews'].append(preview)
                source['preview_pages'].append(dest)
        assert number == item['pages']
    data['booklet_pages'] = booklet_page - 1


def intro_pdf(data):
    pdfmetrics.registerFont(TTFont('WindowCN', 'C:/Windows/Fonts/msyh.ttc'))
    out = io.BytesIO()
    c = canvas.Canvas(out, pagesize=(842, 595), invariant=1, pageCompression=1)
    c.setTitle('璞荟铭庭 · 客厅落地窗变更资料册')
    c.setAuthor('PHMT Reference Library')

    def text(value, x, y, size=10.5, width=750, color='#243e49'):
        c.setFont('WindowCN', size)
        c.setFillColor(color)
        line = ''
        for char in value:
            if char == '\n' or pdfmetrics.stringWidth(line + char, 'WindowCN', size) > width:
                c.drawString(x, y, line)
                y -= size * 1.55
                line = '' if char == '\n' else char
            else:
                line += char
        if line:
            c.drawString(x, y, line)
            y -= size * 1.55
        return y

    def header(title, n):
        c.setFillColor('#ecf3f3')
        c.rect(0, 511, 842, 84, fill=1, stroke=0)
        text('PHMT / WINDOW CHANGE / 2026.11.30', 35, 568, 9, color='#476e76')
        text(title, 35, 534, 23)
        c.setStrokeColor('#ccdadd')
        c.line(35, 35, 807, 35)
        text('资料来源、脱敏及证据状态见目录；完整源文件另附。', 35, 19, 8)
        text(str(n), 790, 19, 8)

    header('璞荟铭庭 · 客厅落地窗变更资料册', 1)
    y = text('2025年8月25日公示专题  /  6组资料  /  10个公开源文件  /  45页', 35, 482, 12)
    y = text('核心结论：89㎡边套客厅扩窗，内侧900mm内衬墙仍保留。', 35, y - 15, 17)
    y = text('公示方案及配套附件已取得；规划变更批复和最终外窗竣工节点本轮未取得。', 35, y - 7, 11)
    for row in data['findings']:
        y = text(row['type'] + ' · ' + row['position'], 43, y - 16, 12)
        y = text(row['before'] + ' → ' + row['after'], 43, y - 3, 11)
        y = text('定位：' + row['evidence'], 43, y - 2, 9, color='#55717c')
    text('“落地窗”不能据此理解成室内从地面到窗顶全玻璃通透；900mm内衬墙为文件明确内容。\n2026年的生活阳台/设备平台封窗是另一事项，已在W06单独归档。', 35, y - 19, 10.5)
    c.showPage()
    header('事件时间线与证据层级', 2)
    y = 481
    for event in data['timeline']:
        y = text(event['date'] + '  [' + event['source'] + ']', 35, y, 10.5, width=170)
        # Each timeline row has a stable independent text block.
        event_y = y + 16
        text(event['text'], 218, event_y, 10, width=582)
        y -= 36
    text('所有社区会谈和票数转述均按来源属性标注，不当作主管部门批准文件。', 35, 62, 9, color='#55717c')
    c.showPage()
    header('资料目录与册内页码', 3)
    y = 481
    for item in data['items']:
        pages = item['booklet_pages']
        locator = str(pages[0]) if len(pages) == 1 else f'{pages[0]}—{pages[-1]}'
        y = text(item['id'] + '  ' + item['title'], 35, y, 12, width=670)
        text(locator, 755, y + 18, 12)
        y = text(f"{LABELS[item['kind']]} / {item['pages']}页或张 / {item['published']}", 35, y - 3, 9.5)
        y = text(item['summary'], 35, y - 3, 9.5, width=740) - 14
    c.showPage()
    header('来源、隐私处理与待补文件', 4)
    y = 482
    for source in data['sources']:
        y = text(source['id'] + '  ' + source['title'] + ' · ' + source['level'], 35, y, 10)
        y = text(source['checked'], 35, y - 2, 9, color='#55717c') - 8
    y = text('隐私：W03示例签名、人像、账号/业务记录及W05右侧个人批注栏已真正删除；所有源PDF清理元数据。W02仅为未填模板。未脱敏下载件和OCR只在本地忽略目录，不入Git。', 35, y - 1, 9.5)
    text('待补：' + '；'.join(data['missing']) + '。', 35, y - 5, 9.5)
    c.showPage()
    c.save()
    out.seek(0)
    return out


def build_book(data):
    writer = PdfWriter()
    writer.append(PdfReader(intro_pdf(data)), import_outline=False)
    for i, title in enumerate(['结论与适用户型', '事件时间线', '资料目录', '来源与隐私']):
        writer.add_outline_item(title, i)
    for item in data['items']:
        writer.add_outline_item(item['id'] + ' ' + item['title'], len(writer.pages))
        for source in item['files']:
            file = LIB / source['file']
            if file.suffix == '.pdf':
                writer.append(PdfReader(file), import_outline=False)
            else:
                out = io.BytesIO()
                c = canvas.Canvas(out, pagesize=(842, 705), invariant=1)
                c.setFont('WindowCN', 10)
                c.drawString(28, 683, item['id'] + ' / ' + file.name)
                with Image.open(file) as image:
                    w, h = image.size
                scale = min(786 / w, 625 / h)
                c.drawImage(ImageReader(str(file)), (842 - w * scale) / 2,
                            28 + (625 - h * scale) / 2, w * scale, h * scale)
                c.showPage()
                c.save()
                out.seek(0)
                writer.append(PdfReader(out), import_outline=False)
    writer.add_metadata({'/Title': '璞荟铭庭客厅落地窗与外立面优化变更资料册',
                         '/Author': 'PHMT Reference Library',
                         '/Subject': '2025公示转载附件与2026相关封窗事项；隐私复核版'})
    assert len(writer.pages) == data['booklet_pages'] == 45
    with (LIB / BOOK).open('wb') as output:
        writer.write(output)


def build_html(data):
    esc = html.escape
    findings = ''.join(f"<tr><td>{esc(x['type'])}</td><td>{esc(x['position'])}</td><td>{esc(x['before'])}</td><td>{esc(x['after'])}</td><td><a href='{data['items'][0]['files'][0]['file']}#page={x['page']}' target='_blank' rel='noopener'>方案第{x['page']}页 ↗</a></td></tr>" for x in data['findings'])
    cards, rows, galleries = [], [], []
    for item in data['items']:
        pages = item['booklet_pages']
        locator = str(pages[0]) if len(pages) == 1 else f'{pages[0]}—{pages[-1]}'
        focus = item['focus_pages'][0] if item['focus_pages'] else 1
        preview = item['previews'][focus - 1]['file']
        links = ''.join(f"<a href='{f['file']}' target='_blank' rel='noopener'>{'截图'+str(i+1) if len(item['files'])>1 else '打开完整PDF'} ↗</a>" for i, f in enumerate(item['files']))
        cards.append(f"<article class='card' id='{item['id']}' data-kind='{item['kind']}'><a class='preview' href='{item['files'][0]['file']}' target='_blank' rel='noopener'><img src='{preview}' alt='{esc(item['title'])}'></a><div class='card-body'><span class='tag'>{item['id']} · {LABELS[item['kind']]}</span><h3>{esc(item['title'])}</h3><p>{esc(item['summary'])}</p><p class='muted'>{esc(item['published'])} · {item['pages']}页/张 · 资料册{locator}页</p><div class='links'>{links}<a href='{BOOK}#page={pages[0]}' target='_blank' rel='noopener'>册内定位 ↗</a><a href='{esc(item['source_url'])}' target='_blank' rel='noopener'>来源页 ↗</a></div></div></article>")
        rows.append(f"<tr><td><a href='#{item['id']}' data-jump>{item['id']}</a></td><td>{esc(item['title'])}</td><td>{item['pages']}</td><td><a href='{BOOK}#page={pages[0]}'>{locator}</a></td></tr>")
        figures = []
        for preview in item['previews']:
            target = preview['source_file'] + (f"#page={preview['source_page']}" if preview['source_file'].endswith('.pdf') else '')
            figures.append(f"<figure><a href='{target}' target='_blank' rel='noopener'><img src='{preview['file']}' alt='{item['id']} 第{preview['item_page']}页或张'></a><figcaption>{item['id']} · 第{preview['item_page']}页/张 · 册内{preview['booklet_page']}页</figcaption></figure>")
        galleries.append(f"<details id='pages-{item['id']}'><summary>{item['id']} · {esc(item['title'])} · {item['pages']}页/张</summary><div class='pages'>{''.join(figures)}</div></details>")
    sources = {x['id']: x for x in data['sources']}
    timeline = ''.join(f"<li><b>{esc(x['date'])}</b><p>{esc(x['text'])} <a href='{esc(sources[x['source']]['url'])}' target='_blank' rel='noopener'>[{x['source']}] ↗</a></p></li>" for x in data['timeline'])
    provenance = ''.join(f"<li><a href='{esc(x['url'])}' target='_blank' rel='noopener'>{x['id']} · {esc(x['title'])} ↗</a><p class='muted'>{esc(x['level'])}；{esc(x['checked'])}</p></li>" for x in data['sources'])
    template = (ROOT / 'scripts/window_change_catalog.template.html').read_text(encoding='utf-8')
    replacements = {'FINDINGS': findings, 'CARDS': ''.join(cards), 'ROWS': ''.join(rows),
                    'GALLERIES': ''.join(galleries), 'TIMELINE': timeline, 'SOURCES': provenance}
    for key, value in replacements.items():
        template = template.replace('@@' + key + '@@', value)
    write(LIB / 'index.html', template)


def build_text(data):
    lines = ['# 璞荟铭庭客厅落地窗与外立面优化变更专题', '',
             '[图文目录与逐页预览](index.html) · [45页专题资料册](window-change-dossier.pdf) · [全部公开资料ZIP](window-change-reviewed.zip) · [来源清单](manifest.json) · [CSV目录](sources.csv)', '',
             '**新增：[全户型与窗改整理图册](../floor-plans/README.md)**：A/B/C统一命名、原窗/公示/封窗范围与镜像对照。', '',
             '**采集及隐私复核：2026-11-30。** 6组资料，10个公开源文件，合计41页/张；加4页说明与目录形成45页专题册。', '',
             '## 找到的变更', '',
             '| 户型 | 位置 | 原方案 | 公示新方案 | 依据 |', '| --- | --- | --- | --- | --- |']
    for x in data['findings']:
        lines.append(f"| {x['type']} | {x['position']} | {x['before']} | {x['after']} | [W01第{x['page']}页]({data['items'][0]['files'][0]['file']}#page={x['page']}) |")
    lines += ['', '900mm内衬墙为文件明确内容，不能仅凭“落地窗”一词理解为室内全高通透玻璃。2025方案属于征求意见资料，文件说明最终以规划批复意见为准；本轮未取得该规划变更批复或最终竣工外窗节点。', '',
              '## 资料目录', '', '| 编号 | 资料 | 页数/张数 | 册内页码 |', '| --- | --- | --- | --- |']
    for item in data['items']:
        pages = item['booklet_pages']
        locator = str(pages[0]) if len(pages) == 1 else f'{pages[0]}—{pages[-1]}'
        lines.append(f"| {item['id']} | [{item['title']}]({item['files'][0]['file']}) | {item['pages']} | [{locator}]({BOOK}#page={pages[0]}) |")
    for item in data['items']:
        lines += ['', f"### {item['id']} · {item['title']}", '', item['summary'], '',
                  f"日期：{item['published']}。来源：[{item['source_level']}]({item['source_url']})。"]
        lines += [f"- [{Path(f['file']).name}]({f['file']})：{f['privacy']}" for f in item['files']]
    lines += ['', '## 事件时间线', '']
    source_map = {x['id']: x for x in data['sources']}
    lines += [f"- **{x['date']}**：{x['text']} [{x['source']}]({source_map[x['source']]['url']})" for x in data['timeline']]
    lines += ['', '## 来源核验与缺件', '', data['original_publication_access'], '',
              '公示原链接：[' + data['original_publication_url'] + '](' + data['original_publication_url'] + ')。附图与附件经社区转载页取得；不能标成从规划部门取得的批准图纸。', '']
    lines += ['- ' + x for x in data['missing']]
    lines += ['', '## 隐私与版本', '',
              '- W03示例签名、人像、账号及业务记录区域和W05右侧个人批注栏已真正删除；不是可移除遮盖层。所有源PDF均清理元数据。W02为未填写模板。',
              '- 未脱敏原件、下载过程网页和OCR仅留本地Git忽略目录。公开manifest记录源哈希与公开副本哈希，签名/号码不写入报告。',
              '- W06是2026年阳台及设备平台封窗选项，独立标注；不得替代2025客厅扩窗方案。',
              '- 票数和会谈消息为社区记录，未取得完整公证书和主管部门批准文件。图片与源文件版权归原权利人。',
              '- 本轮为资料入库，不据公示图直接认定房屋实际窗墙节点。', '']
    lines[2:2] = ['**当前重绘：[2025落地窗全房间图册](../room-plans-2025/README.md)**：仅2025外窗方案，A/B/C全套及31个房间图；生活阳台、设备平台暂不封窗。', '']
    write(LIB / 'README.md', current_atlas_readme(audit_readme('\n'.join(lines))))
    with (LIB / 'sources.csv').open('w', newline='', encoding='utf-8-sig') as output:
        columns = ['id', 'title', 'kind', 'published', 'source_url', 'file', 'pages', 'bytes',
                   'sha256', 'source_sha256', 'privacy', 'booklet_pages']
        writer = csv.DictWriter(output, fieldnames=columns, extrasaction='ignore', lineterminator='\n')
        writer.writeheader()
        for item in data['items']:
            for file in item['files']:
                writer.writerow({**item, **file, 'booklet_pages': ','.join(map(str, item['booklet_pages']))})


def build():
    for name in json.loads((ROOT / 'scripts/privacy-blocked-paths.json').read_text(encoding='utf-8'))['paths']:
        if (ROOT / name).exists():
            raise ValueError('Withdrawn private source must not be published: ' + name)
    data = json.loads((LIB / 'manifest.json').read_text(encoding='utf-8'))
    assert len(data['items']) == 6 and sum(x['pages'] for x in data['items']) == 41
    build_previews(data)
    write(LIB / 'manifest.json', json.dumps(data, ensure_ascii=False, indent=2) + '\n')
    build_book(data)
    build_html(data)
    build_text(data)
    files = ['README.md', 'manifest.json', 'sources.csv', 'index.html', BOOK]
    files += [x['file'] for item in data['items'] for x in item['files']]
    files += [x['file'] for item in data['items'] for x in item['previews']]
    with zipfile.ZipFile(LIB / ZIP, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as package:
        for name in files:
            info = zipfile.ZipInfo('window-change-2025/' + name, (2026, 11, 30, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            package.writestr(info, (LIB / name).read_bytes())
    files.append(ZIP)
    hashes = {}
    for name in files:
        target = PUBLIC / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(LIB / name, target)
        hashes[name] = hashlib.sha256(target.read_bytes()).hexdigest()
    write(LIB / 'assets.sha256.json', json.dumps(hashes, indent=2) + '\n')
    write(PUBLIC / 'assets.sha256.json', json.dumps(hashes, indent=2) + '\n')
    print(json.dumps({'entries': 6, 'source_files': 10, 'source_pages': 41, 'booklet_pages': 45,
                      'public_resources': len(files), 'booklet_bytes': (LIB / BOOK).stat().st_size,
                      'zip_bytes': (LIB / ZIP).stat().st_size}))


if __name__ == '__main__':
    build()

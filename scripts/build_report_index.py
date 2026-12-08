"""Build the quality-report landing page as a dated index of every report."""
from pathlib import Path
import html
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'docs/quality-report'
TITLE = re.compile(r'<title>(.*?)</title>', re.S)

# Reports whose directory only holds images for a sibling flat page.
ASSET_ONLY = {
    'atmosphere', 'bathroom-rebuild', 'brightness', 'compact', 'daylight-strength',
    'exposure-overlap', 'furniture-placement', 'ground-flicker', 'mouse-release',
    'orbit-exposure', 'pillow-fix', 'room-refinements', 'seams', 'site-environment',
    'static-bake', 'surface-fixes', 'window-89a',
}

NOTES = {
    'cold-start-cutaway': '清缓存首开限速数据 · 16位无损传输、预合成照明与三维黑面修正',
    'release-v1-2-20261208': 'v1.2发布 · 旧资源清理、简单功能/效果跑测与正式站验收',
    'privacy-review-20261208': '全部分支/标签与可达历史复审 · 6 次提交个人邮箱已清理，GitHub 旧缓存仍待处理',
    'release-review-20261208': '候选 52ba4a7 · 当前资源全量公开核对、65C与手机流程复核；正式版未发布',
    'aud12-closeout': '65C次卧窄柜与开柜/通路取舍 · 手机模拟持续运行、上下文恢复',
    'release-review-20261204': '候选 44158a6 · 576 请求组合、388 稳定画布、14 缓存/故障场景',
    'lighting-quality': '离线光照配方 v2 · 固定与自动曝光同机位对比、实际下载量',
    'fixture-door-mounting': '三户型门铰链与花洒/镜柜/电视支撑复核',
    'orbit-daylight': '三维全天常亮与切时段曝光过渡',
    'c-redesign-debug': '共面归属、模型调试视图与 65C 次卧/卫浴修订',
    'community-night': 'AUD-11 夜景辨识度与曝光过渡',
    'sofa-wall-20261203': '默认家装 A、65C 沙发改南墙、89B b-wall-09 补实墙',
    'middle-decor': '89B / 65C 家装 A 家具通路与门靠墙',
    'middle-envelope': 'B/C 外表面与整栋配准',
    'p1-lighting-motion': 'AUD-09 兼容照明修复与移动镜头逐帧',
    'resource-optimization': '资源优化标准 v2 · 差分、重压缩、量化传输',
    'resource-loading': '拆分资源、按需下载与独立缓存验证',
    'residence-dining': '楼号/楼层/户号选择与 89B 餐区',
    'apartments': '89B / 65C 接入与实际画面',
    'audit-20261202': '效果审计 · AUD-09—12 立项',
    'audit-20261201': '三户型效果与启动审计',
    'release-preparation-20261202': '候选 cab49c0 发布准备（已被 12-04 审核取代）',
    'rebuild-20261125': 'V16 家装 A 资产与材质重建（此前占用索引位的报告）',
}


RENAMED = {'rebuild-20261125.html': 'docs/quality-report/index.html'}


def commit_date(path: Path) -> str:
    rel = path.relative_to(ROOT).as_posix()
    # New generated reports can declare their publication date before their
    # first commit; later rebuilds still use the recorded Git addition date.
    for candidate in (rel, RENAMED.get(path.name)):
        if not candidate:
            continue
        out = subprocess.run(
            ['git', 'log', '--diff-filter=A', '--format=%ad', '--date=short', '-1', '--', candidate],
            cwd=ROOT, capture_output=True, text=True,
        ).stdout.strip().splitlines()
        if out:
            return out[-1]
    evidence = path.parent / 'evidence.json'
    if evidence.exists():
        declared = json.loads(evidence.read_text(encoding='utf-8')).get('date', '')
        if isinstance(declared, str) and re.fullmatch(r'\d{4}-\d{2}-\d{2}', declared):
            return declared
    return ''


def title_of(page: Path) -> str:
    match = TITLE.search(page.read_text(encoding='utf-8', errors='ignore')[:4000])
    return html.unescape(match.group(1).strip()) if match else page.stem


def collect() -> list[dict]:
    reports = []
    for directory in sorted(OUT.iterdir()):
        if not directory.is_dir() or directory.name in ASSET_ONLY:
            continue
        page = directory / 'index.html'
        if not page.exists():
            continue
        reports.append({
            'href': f'{directory.name}/',
            'title': title_of(page),
            'date': commit_date(page),
            'note': NOTES.get(directory.name, ''),
        })
    for page in sorted(OUT.glob('*.html')):
        if page.name == 'index.html':
            continue
        reports.append({
            'href': page.name,
            'title': title_of(page),
            'date': commit_date(page),
            'note': NOTES.get(page.stem, ''),
        })
    reports.sort(key=lambda item: (item['date'], item['title']), reverse=True)
    return reports


STYLE = """*{box-sizing:border-box}body{margin:0;background:#f4f3ee;color:#2c3931;font:15px/1.7 system-ui,"Microsoft YaHei",sans-serif}
main{max-width:1000px;margin:auto;padding:46px 28px 70px}a{color:#2c6952}
h1{font-size:clamp(27px,4vw,40px);line-height:1.25;letter-spacing:-1px;margin:12px 0 14px}
h2{font-size:19px;margin:34px 0 10px;padding-bottom:7px;border-bottom:1px solid #d9ded2}
.eyebrow{font-size:12px;letter-spacing:2px;color:#667461}
p{max-width:860px}.notice{background:#e9eadf;border-left:3px solid #8a916e;padding:13px 17px;border-radius:4px;margin:20px 0}
ul{list-style:none;padding:0;margin:0}
li{background:#fff;border:1px solid #dddcd0;border-radius:8px;padding:13px 17px;margin-bottom:9px;display:flex;gap:16px;align-items:baseline;flex-wrap:wrap}
li time{font-variant-numeric:tabular-nums;color:#69736a;font-size:13px;min-width:88px}
li a{font-weight:600;text-decoration:none}li a:hover{text-decoration:underline}
li span{color:#69736a;font-size:13px;flex:1 1 320px}
a:focus-visible{outline:3px solid #bf8d3a;outline-offset:3px}
footer{border-top:1px solid #d7ddce;margin-top:34px;padding-top:18px;font-size:12px;color:#667064}
@media(max-width:650px){main{padding:26px 16px 44px}li{gap:5px}li time{min-width:0}}"""


def render(reports: list[dict]) -> str:
    latest_review = next((r['href'] for r in reports if r['href'].startswith('release-v1-2-')), None) or next((r['href'] for r in reports if r['href'].startswith('release-review-')), 'release-review-20261204/')
    groups: dict[str, list[dict]] = {}
    for report in reports:
        groups.setdefault(report['date'][:7] or '未记录', []).append(report)
    body = []
    for month in sorted(groups, reverse=True):
        body.append(f'<h2>{html.escape(month)}</h2><ul>')
        for report in groups[month]:
            note = f"<span>{html.escape(report['note'])}</span>" if report['note'] else ''
            body.append(
                f"<li><time>{html.escape(report['date'] or '—')}</time>"
                f"<a href=\"{html.escape(report['href'])}\">{html.escape(report['title'])}</a>{note}</li>"
            )
        body.append('</ul>')
    return (
        '<!doctype html><html lang="zh-CN"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta name="robots" content="noindex,nofollow">'
        '<title>验证与效果报告索引 · 璞荟铭庭</title>'
        f'<style>{STYLE}</style></head><body><main>'
        '<div class="eyebrow">杭州 · 璞荟铭庭 / QUALITY REPORTS</div>'
        '<h1>验证与效果报告索引</h1>'
        '<p>本页按日期列出 <code>docs/quality-report/</code> 下的全部报告。日期是该报告首次进入仓库的提交日期，'
        '不是其中结论的复核日期；较早的报告保留为历史记录，其版本号、资源形态和问题状态可能已被后续报告取代。</p>'
        f'<div class="notice">候选版本、检查范围与剩余条件以最新一份<a href="{html.escape(latest_review)}">发布前审核</a>为准。'
        '正式站始终使用 <code>release</code>，开发与审核内容在 <code>main</code> 测试站。'
        '报告中的实际画面均来自真实 WebGL 画布，手机结果为视口与 UA 模拟，不代表真机验收。</div>'
        + ''.join(body) +
        '<footer>由 <code>scripts/build_report_index.py</code> 扫描目录生成，新增报告后重新运行即可更新。</footer>'
        '</main></body></html>'
    )


reports = collect()
(OUT / 'index.html').write_text(render(reports), encoding='utf-8')
(OUT / 'report-index.json').write_text(
    json.dumps({'count': len(reports), 'reports': reports}, ensure_ascii=False, indent=2) + '\n',
    encoding='utf-8',
)
print(f'Report index built with {len(reports)} reports')

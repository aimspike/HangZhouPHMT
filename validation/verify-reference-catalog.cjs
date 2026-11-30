// Verify the real catalog, every published asset and desktop/mobile interactions.
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const assert = require('assert/strict');
const {chromium} = require(process.env.PLAYWRIGHT_MODULE);
const root = path.resolve(__dirname, '..');
const local = path.join(root, 'docs/library/phmt-drawings');
const base = new URL(process.env.CATALOG_URL || 'http://127.0.0.1:8879/docs/library/phmt-drawings/');
const hash = bytes => crypto.createHash('sha256').update(bytes).digest('hex');
const report = {url: base.href, assets: [], cases: [], errors: []};
const evidence = process.env.CATALOG_EVIDENCE || path.join(root, 'validation/reference-catalog.json');

(async () => {
  try {
    const manifest = JSON.parse(fs.readFileSync(path.join(local, 'manifest.json')));
    assert.equal(manifest.items.length, 19);
    assert.equal(manifest.items.filter(item => item.pages).length, 4);
    assert.equal(manifest.items.reduce((sum, item) => sum + (item.pages || 0), 0), 6);
    for (const item of manifest.items) {
      const original = fs.readFileSync(path.join(root, 'references/phmt/drawings', item.file));
      assert.equal(hash(original), item.sha256, item.id);
      assert.equal(original.length, item.bytes, item.id);
      assert.deepEqual(original, fs.readFileSync(path.join(local, item.file)));
    }
    const assets = Object.entries(JSON.parse(fs.readFileSync(path.join(local, 'assets.sha256.json'))));
    for (let i = 0; i < assets.length; i += 5) {
      const results = await Promise.allSettled(assets.slice(i, i + 5).map(async ([name, expected]) => {
        const response = await fetch(new URL(name, base), {signal: AbortSignal.timeout(90000)});
        assert.equal(response.status, 200, name);
        assert.equal(hash(Buffer.from(await response.arrayBuffer())), expected, name);
        return name;
      }));
      for (const result of results) {
        if (result.status === 'rejected') throw result.reason;
        report.assets.push(result.value);
      }
    }
    const browser = await chromium.launch({executablePath: process.env.CHROME_PATH || 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: true});
    try {
      for (const viewport of [{width: 1280, height: 900}, {width: 390, height: 844}, {width: 320, height: 740}, {width: 740, height: 360}]) {
        const page = await browser.newPage({viewport});
        const external = [];
        page.on('pageerror', error => report.errors.push(error.message));
        page.on('request', request => {if (new URL(request.url()).origin !== base.origin) external.push(request.url());});
        await page.goto(base.href);
        await page.waitForFunction(() => [...document.images].every(image => image.complete && image.naturalWidth > 0));
        assert.equal(await page.locator('.card').count(), 19);
        assert.equal(await page.locator('tbody tr').count(), 19);
        assert.equal(await page.locator('.lead').count(), 6);
        assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
        const categories = {official: 4, huxing: 3, planning: 4, effect: 3, photo: 2, neighbor: 3};
        for (const [category, count] of Object.entries(categories)) {
          await page.locator(`[data-filter="${category}"]`).click();
          assert.equal(await page.locator('.card:visible').count(), count);
          assert.equal(await page.locator(`[data-filter="${category}"]`).getAttribute('aria-pressed'), 'true');
        }
        await page.locator('[data-filter="all"]').click();
        await page.locator('#search').fill('户型 / 约89');
        assert.equal(await page.locator('.card:visible').count(), 2); // A and B sales floor plans.
        await page.locator('#search').fill('G01');
        assert.equal(await page.locator('.card:visible').count(), 1);
        assert.equal(await page.locator('.card:visible').getAttribute('id'), 'G01');
        await page.locator('#search').fill('不存在的资料关键词');
        assert.equal(await page.locator('.card:visible').count(), 0);
        assert(await page.locator('#empty').isVisible());
        // Directory links must reveal their target even when it was filtered out.
        await page.locator('a[data-jump][href="#H03"]').click();
        assert(await page.locator('#H03').isVisible());
        assert.equal(await page.locator('.card:visible').count(), 19);
        assert.equal(await page.locator('#search').inputValue(), '');
        assert.equal(await page.locator('#H03 a[href^="catalog-redacted.pdf#page="]').getAttribute('href'), 'catalog-redacted.pdf#page=11');
        assert.deepEqual(external, []);
        const file = path.join(root, `work/reference-catalog/catalog-${viewport.width}.png`);
        await page.goto(base.href);
        await page.waitForFunction(() => [...document.images].every(image => image.complete && image.naturalWidth > 0));
        await page.screenshot({path: file, fullPage: false});
        report.cases.push({...viewport, images: 19, categories: 6, search: 'passed', directoryJump: 'passed', externalRequests: 0, overflow: false});
        await page.close();
      }
      assert.deepEqual(report.errors, []);
      report.result = 'passed';
    } finally {
      await browser.close();
    }
  } finally {
    fs.writeFileSync(evidence, JSON.stringify(report, null, 2) + '\n');
  }
})().catch(error => {console.error(error); process.exitCode = 1;});

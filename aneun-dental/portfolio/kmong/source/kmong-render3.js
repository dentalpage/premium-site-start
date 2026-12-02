// usage: node kmong-render.js <dir>  — renders <dir>/*.html to PNG at their body width
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const dir = path.resolve(process.argv[2]);
(async () => {
  const b = await chromium.launch({ proxy: { server: process.env.HTTPS_PROXY } });
  for (const f of fs.readdirSync(dir).filter((x) => x.endsWith('.html')).sort()) {
    const w = f.startsWith('thumb') ? 1200 : 1122;
    const p = await b.newPage({ viewport: { width: w, height: 1200 } });
    await p.goto('file://' + path.join(dir, f), { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(500);
    const h = await p.evaluate(() => document.documentElement.scrollHeight);
    const out = path.join(dir, 'out', f.replace('.html', '.png'));
    await p.screenshot({ path: out, fullPage: !f.startsWith('thumb') });
    console.log(f, w, f.startsWith('thumb') ? 1200 : h);
    await p.close();
  }
  await b.close();
})();

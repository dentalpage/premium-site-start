// Captures every section of the live site as its own image (desktop d-*, mobile m-*).
const { chromium } = require('playwright');
const out = process.argv[2];
(async () => {
  const b = await chromium.launch({ proxy: { server: process.env.HTTPS_PROXY } });
  for (const vp of [{ n: 'd', w: 1440, h: 900, s: 1, m: false }, { n: 'm', w: 390, h: 844, s: 2, m: true }]) {
    const ctx = await b.newContext({ viewport: { width: vp.w, height: vp.h }, deviceScaleFactor: vp.s, isMobile: vp.m, hasTouch: vp.m, ignoreHTTPSErrors: true });
    const p = await ctx.newPage();
    await p.goto('https://anundental.sixshop.site/', { waitUntil: 'load', timeout: 90000 });
    await p.addStyleTag({ content: '#adBanner{display:none!important}.cta-dock{display:none!important}' });
    const H = await p.evaluate(() => document.documentElement.scrollHeight);
    for (let y = 0; y < H; y += 300) { await p.mouse.wheel(0, 300); await p.waitForTimeout(100); }
    await p.waitForTimeout(1500);
    await p.evaluate(() => scrollTo(0, 0));
    await p.waitForTimeout(500);
    await p.addStyleTag({ content: 'section.global-top{position:static!important}' });
    const secs = await p.$$('section[data-section-id]');
    for (let i = 0; i < secs.length; i++) {
      const s = secs[i];
      const info = await s.evaluate((e) => ({ cls: e.className.slice(0, 40), h: Math.round(e.getBoundingClientRect().height), t: (e.innerText || '').replace(/\s+/g, ' ').slice(0, 110) }));
      if (info.h < 40) continue;
      await s.screenshot({ path: `${out}/${vp.n}-${String(i).padStart(2, '0')}.png` });
      console.log(vp.n, i, info.h, info.cls, '|', info.t);
    }
    await ctx.close();
  }
  await b.close();
})();

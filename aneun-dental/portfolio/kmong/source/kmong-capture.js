// usage: node kmong-capture.js <outDir>
// Captures the live 아는치과 site for portfolio images (full pages + feature shots).
const { chromium } = require('playwright');
const path = require('path');
const out = process.argv[2];
const URL = 'https://anundental.sixshop.site/';

async function reveal(p) {
  // Sixshop shows each block only after it scrolls into view
  const h = await p.evaluate(() => document.documentElement.scrollHeight);
  for (let y = 0; y < h; y += 300) { await p.evaluate((v) => scrollTo(0, v), y); await p.waitForTimeout(120); }
  await p.waitForTimeout(1200);
  await p.evaluate(() => scrollTo(0, 0));
  await p.waitForTimeout(800);
}
const hideAd = (p) => p.addStyleTag({ content: '#adBanner{display:none!important}' });

(async () => {
  const b = await chromium.launch({ proxy: { server: process.env.HTTPS_PROXY } });
  for (const vp of [{ n: 'desktop', w: 1440, h: 900, s: 1 }, { n: 'mobile', w: 390, h: 844, s: 2 }]) {
    const ctx = await b.newContext({ viewport: { width: vp.w, height: vp.h }, deviceScaleFactor: vp.s, isMobile: vp.n === 'mobile', hasTouch: vp.n === 'mobile', ignoreHTTPSErrors: true });
    const p = await ctx.newPage();
    await p.goto(URL, { waitUntil: 'load', timeout: 90000 });
    await hideAd(p);
    await p.waitForTimeout(2000);
    await p.screenshot({ path: path.join(out, `${vp.n}-hero.png`) });
    await reveal(p);
    // full page without the floating dock (it would be stamped at one spot)
    await p.addStyleTag({ content: '.cta-dock{display:none!important}' });
    await p.screenshot({ path: path.join(out, `${vp.n}-full.png`), fullPage: true });
    // section positions for cropping
    const secs = await p.evaluate(() => [...document.querySelectorAll('section[data-section-id]')].map((s) => { const r = s.getBoundingClientRect(); return { y: Math.round(r.top + scrollY), h: Math.round(r.height), cls: s.className.slice(0, 30) }; }));
    console.log(vp.n, JSON.stringify(secs));
    await ctx.close();

    // feature shots: dock visible after hero, and booking form
    const ctx2 = await b.newContext({ viewport: { width: vp.w, height: vp.h }, deviceScaleFactor: vp.s, isMobile: vp.n === 'mobile', hasTouch: vp.n === 'mobile', ignoreHTTPSErrors: true });
    const q = await ctx2.newPage();
    await q.goto(URL, { waitUntil: 'load', timeout: 90000 });
    await hideAd(q);
    await reveal(q);
    const doctorY = await q.evaluate(() => { const d = document.getElementById('first-visit'); return d ? d.getBoundingClientRect().top + scrollY - 80 : 1400; });
    await q.evaluate((v) => scrollTo(0, v), doctorY);
    await q.waitForTimeout(1200);
    await q.screenshot({ path: path.join(out, `${vp.n}-dock.png`) });
    await q.evaluate(() => window.dispatchEvent(new CustomEvent('aneun:book')));
    await q.waitForTimeout(900);
    await q.screenshot({ path: path.join(out, `${vp.n}-booking.png`) });
    await ctx2.close();
  }
  await b.close();
})();

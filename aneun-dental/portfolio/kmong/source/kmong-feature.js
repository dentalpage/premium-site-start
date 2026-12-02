const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ proxy: { server: process.env.HTTPS_PROXY } });
  for (const vp of [{ n: 'desktop', w: 1440, h: 900, s: 1, steps: 4 }, { n: 'mobile', w: 390, h: 844, s: 2, steps: 6 }]) {
    const p = await (await b.newContext({ viewport: { width: vp.w, height: vp.h }, deviceScaleFactor: vp.s, isMobile: vp.n === 'mobile', hasTouch: vp.n === 'mobile', ignoreHTTPSErrors: true })).newPage();
    await p.goto('https://anundental.sixshop.site/?v=' + Date.now(), { waitUntil: 'load', timeout: 90000 });
    await p.waitForTimeout(2000);
    for (let i = 0; i < vp.steps; i++) { await p.mouse.wheel(0, 400); await p.waitForTimeout(350); }
    await p.waitForTimeout(1500);
    await p.screenshot({ path: `kmong/shots/${vp.n}-dock.png` });
    await p.evaluate(() => window.dispatchEvent(new CustomEvent('aneun:book')));
    await p.waitForTimeout(900);
    await p.screenshot({ path: `kmong/shots/${vp.n}-booking.png` });
  }
  await b.close();
})();

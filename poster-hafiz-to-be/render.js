// Render the posters with the pre-installed Playwright.
// Usage: node render.js   ->  poster.png (2160x2160) and poster-a4.png (2480x3508, A4 at 300 dpi),
//           poster-landscape.png (3508x2480, landscape A4 at 300 dpi)
const { chromium } = require('playwright');
const path = require('path');
const jobs = [
  { html: 'index.html', out: 'poster.png', w: 1080, h: 1080 },
  { html: 'index-a4.html', out: 'poster-a4.png', w: 1240, h: 1754 },
  { html: 'index-landscape.html', out: 'poster-landscape.png', w: 1754, h: 1240 },
];
(async () => {
  const browser = await chromium.launch();
  for (const j of jobs) {
    const page = await browser.newPage({ viewport: { width: j.w, height: j.h }, deviceScaleFactor: 2 });
    await page.goto('file://' + path.join(__dirname, j.html), { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: path.join(__dirname, j.out) });
    await page.close();
  }
  await browser.close();
})();

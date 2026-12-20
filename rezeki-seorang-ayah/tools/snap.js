// node tools/snap.js <out_dir> <t1> <t2> ...  -> PNG frames (half size) for checking
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [out, ...ts] = process.argv.slice(2);
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 0.5 });
  pg.on('pageerror', e => console.error('PAGEERR', e.message));
  await pg.goto('file://' + path.resolve(__dirname, '../anim/index.html') + '?t=0');
  await pg.evaluate(() => window.FILM_READY);
  for (const t of ts) {
    await pg.evaluate(t => window.renderFrame(t), parseFloat(t));
    await pg.screenshot({ path: `${out}/f_${t}.png` });
  }
  await b.close();
})();

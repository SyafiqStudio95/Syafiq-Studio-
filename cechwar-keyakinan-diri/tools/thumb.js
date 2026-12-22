// node tools/thumb.js -> thumbnail.png
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => { const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files', '--ignore-gpu-blocklist'] }), pg = await b.newPage(); pg.on('pageerror', e => console.log('ERR', e.message));
  await pg.goto('file://' + path.resolve(__dirname, '../anim/index.html') + '?rs=1'); await pg.waitForFunction('window.FILM_READY', null, { timeout: 60000 });
  const d = await pg.evaluate(() => { window.thumbnail(); return document.getElementById('out').toDataURL('image/png').slice(22); }); fs.writeFileSync(path.resolve(__dirname, '../thumbnail.png'), Buffer.from(d, 'base64')); await b.close(); })();

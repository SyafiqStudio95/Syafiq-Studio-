// node tools/snap.js <folder> t1 t2 ...  -> semak bingkai terpilih (tiga pelayar serentak)
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => { const [dir, ...T] = process.argv.slice(2); fs.mkdirSync(dir, { recursive: true }); const N = Math.min(3, T.length), b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files', '--ignore-gpu-blocklist'] });
  await Promise.all([...Array(N)].map(async (_, k) => { const pg = await b.newPage(); pg.on('pageerror', e => console.log('ERR', e.message, (e.stack || '').split('\n')[1])); pg.on('console', m => m.type() === 'error' && console.log(m.text().slice(0, 300)));
    await pg.goto('file://' + path.resolve(__dirname, '../anim/index.html') + '?rs=' + (process.env.RS || .5)); await pg.waitForFunction('window.FILM_READY', null, { timeout: 40000 });
    const mine = T.slice(Math.floor(k * T.length / N), Math.floor((k + 1) * T.length / N));
    for (const t of mine) try { const t0 = Date.now(), d = await pg.evaluate(t => window.grab(t), +t); fs.writeFileSync(`${dir}/f${String(+t).padStart(6, '0')}.jpg`, Buffer.from(d, 'base64')); if (process.env.V) console.log(t, Date.now() - t0); } catch (e) { console.log('ERR', t, e.message.slice(0, 500)); } })); await b.close(); })();

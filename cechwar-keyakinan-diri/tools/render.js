// node tools/render.js [pekerja=3] -> out/video.mp4 (tanpa audio). Setiap syot jadi satu segmen; segmen siap tidak diulang.
const { chromium } = require('playwright'), { spawn, execFileSync } = require('child_process'), fs = require('fs'), path = require('path');
const O = path.resolve(__dirname, '../out'), SEG = O + '/seg', RS = process.env.RS || .8, FPS = 30, LEN = 90; fs.mkdirSync(SEG, { recursive: true });
(async () => {
  const TL = require('./timeline.json'), n = Math.round(TL.duration * FPS), q = []; for (let i = 0; i < n; i += LEN) q.push([i, Math.min(n, i + LEN)]);
  const name = i => `${SEG}/s${String(i).padStart(5, '0')}.mp4`, all = q.map(s => name(s[0])), todo = q.filter(s => !fs.existsSync(name(s[0]))); let done = 0; const T0 = Date.now(), W = +(process.argv[2] || 3);
  await Promise.all([...Array(W)].map(async () => {
    const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--allow-file-access-from-files', '--ignore-gpu-blocklist'] }), pg = await b.newPage(); pg.on('pageerror', e => console.error('PAGEERR', e.message));
    await pg.goto('file://' + path.resolve(__dirname, '../anim/index.html') + '?rs=' + RS); await pg.waitForFunction('window.FILM_READY', null, { timeout: 60000 });
    for (let s; (s = todo.shift());) { const f = name(s[0]), tmp = f + '.part.mp4';
      const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', FPS, '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-threads', '1', '-crf', '17', '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-vf', 'scale=in_range=full:out_range=tv:out_color_matrix=bt709', '-r', FPS, tmp].map(String), { stdio: ['pipe', 'inherit', 'inherit'] });
      for (let i = s[0]; i < s[1]; i++) { const d = Buffer.from(await pg.evaluate(t => window.grab(t), (i + .001) / FPS), 'base64'); if (!ff.stdin.write(d)) await new Promise(r => ff.stdin.once('drain', r)); done++; }
      ff.stdin.end(); const c = await new Promise(r => ff.on('close', r)); if (c) throw Error('ffmpeg ' + c); fs.renameSync(tmp, f); console.log(path.basename(f), done, 'bingkai', ((Date.now() - T0) / 1000 / done).toFixed(2), 's/bingkai'); }
    await b.close(); }));
  fs.writeFileSync(SEG + '/list.txt', all.map(f => `file '${f}'`).join('\n')); execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', SEG + '/list.txt', '-c', 'copy', O + '/video.mp4']); console.log('siap', O + '/video.mp4');
})();

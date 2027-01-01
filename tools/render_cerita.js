// Rekam cerita 15 detik dari demo/chibi.html frame demi frame, lalu jadikan MP4 1080x1920.
// Pakai: node tools/render_cerita.js [keluaran.mp4] [musik.wav]   (perlu playwright dan ffmpeg)
// Musik dibuat lebih dulu: python3 tools/musik_cerita.py musik.wav
// Beberapa halaman bekerja bersamaan; setiap frame hanya bergantung pada waktunya.
const {chromium} = require('playwright'), {spawn} = require('child_process'), path = require('path');
const FPS = 60, DETIK = 15, N = FPS*DETIK, P = 3, out = process.argv[2] || 'cerita.mp4', wav = process.argv[3];
(async () => {
  const b = await chromium.launch(), F = Array(N);
  await Promise.all([...Array(P).keys()].map(async k => {
    const p = await b.newPage({viewport: {width: 180, height: 320}}); await p.addInitScript(() => { window.REKAM = true; });
    p.on('pageerror', e => { console.error(e.message); process.exit(1); }); await p.route('**fonts*/**', r => r.abort());
    await p.goto('file://' + path.resolve(__dirname, '../demo/chibi.html')); await p.waitForFunction(() => window.bingkai);
    for (let i = k; i < N; i += P) F[i] = Buffer.from((await p.evaluate(t => window.bingkai(t), i/FPS)).split(',')[1], 'base64');
  }));
  await b.close();
  const f = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', FPS, '-c:v', 'png', '-i', '-', ...(wav ? ['-i', wav] : []),
    '-vf', 'scale=1080:1920:flags=neighbor:out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-tune', 'animation', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
    ...(wav ? ['-c:a', 'aac', '-b:a', '192k'] : []), '-t', DETIK, '-movflags', '+faststart', out], {stdio: ['pipe', 'inherit', 'inherit']});
  for (const q of F) if (!f.stdin.write(q)) await new Promise(r => f.stdin.once('drain', r));
  f.stdin.end(); f.on('close', c => { console.log(c ? 'gagal' : 'selesai ' + out); process.exit(c); });
})();

// Renders a page to numbered JPEG frames. vtime.js replaces the page's clocks, so every animation advances exactly one frame per shot.
// usage: node render.mjs <url> <out_dir> [fps=60] [scale=0.5] [max_seconds|0] [blur=0|1]
// blur=1: a frame in which the picture moves fast is shot as several sub-frames across a 70% shutter and averaged (real motion blur).
// The page says how fast it is moving through window.__speedAt(seconds) -> stage pixels per 60th of a second.
import { spawn, spawnSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const [url, outDir, fpsArg = '60', scaleArg = '0.5', maxArg, blurArg = '0'] = process.argv.slice(2);
const BLUR = blurArg === '1', SHUTTER = 0.7, MAX_SUB = 14;
const fps = +fpsArg, scale = +scaleArg, PORT = 9333 + Math.floor(Math.random() * 500);
fs.mkdirSync(outDir, { recursive: true });
const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'render-'));
const chrome = spawn('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', ['--headless=new', `--remote-debugging-port=${PORT}`, `--user-data-dir=${profile}`,
  '--hide-scrollbars', '--no-first-run', '--window-size=1920,1080', '--autoplay-policy=no-user-gesture-required', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let target;
for (let i = 0; i < 60 && !target; i++) { await sleep(250); try { target = (await (await fetch(`http://127.0.0.1:${PORT}/json/list`)).json()).find(t => t.type === 'page'); } catch {} }
if (!target) { chrome.kill(); throw new Error('Chrome did not start'); }
const ws = new WebSocket(target.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map(), waiters = new Map();
ws.addEventListener('message', m => {
  const d = JSON.parse(m.data);
  if (d.id && pending.has(d.id)) { const { res, rej } = pending.get(d.id); pending.delete(d.id); d.error ? rej(new Error(d.error.message)) : res(d.result); }
  else if (d.method === 'Runtime.exceptionThrown') console.log('PAGE ERROR:', d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text);
  else if (d.method && waiters.has(d.method)) { const w = waiters.get(d.method); waiters.delete(d.method); w(d.params); }
});
const send = (method, params = {}) => new Promise((res, rej) => { pending.set(++id, { res, rej }); ws.send(JSON.stringify({ id, method, params })); });
const once = method => new Promise(r => waiters.set(method, r));
const evaluate = async expr => (await send('Runtime.evaluate', { expression: expr, returnByValue: true })).result.value;

await send('Page.enable'); await send('Runtime.enable');
await send('Emulation.setDeviceMetricsOverride', { width: 1920, height: 1080, deviceScaleFactor: scale, mobile: false });
await send('Page.addScriptToEvaluateOnNewDocument', { source: fs.readFileSync(new URL('./vtime.js', import.meta.url), 'utf8') });
await send('Page.navigate', { url });
for (let i = 0; i < 200 && !(await evaluate('window.__ready === true')); i++) await sleep(100);
const total = Math.min(+(await evaluate('window.__total')), +maxArg > 0 ? +maxArg : 1e9), frames = Math.ceil(total * fps);
const pre = +(await evaluate('window.__preroll || 0'));     // let the page run unseen first, so the film opens on settled content
for (let k = 0; k < Math.ceil(pre * 30); k++) await evaluate(`window.__vt.step(${1000 / 30})`);
const t0 = Date.now();
const subDir = path.join(profile, 'sub'); fs.mkdirSync(subDir);
const shoot = async () => Buffer.from((await send('Page.captureScreenshot', { format: 'jpeg', quality: BLUR ? 96 : 93 })).data, 'base64');
let shots = 0;
for (let f = 0; f < frames; f++) {
  const out = path.join(outDir, `f_${String(f).padStart(5, '0')}.jpg`);
  const speed = BLUR ? +(await evaluate('window.__speedAt ? window.__speedAt(window.__t()) : 0')) || 0 : 0;
  const n = Math.max(1, Math.min(MAX_SUB, Math.ceil(speed / 3.5))), keep = Math.max(1, Math.ceil(n * SHUTTER)), subs = [];
  for (let k = 0; k < n; k++) { await evaluate(`window.__vt.step(${1000 / fps / n})`); if (k >= n - keep) subs.push(await shoot()); }
  shots += subs.length;
  if (subs.length === 1) fs.writeFileSync(out, subs[0]);
  else {
    subs.forEach((b, k) => fs.writeFileSync(path.join(subDir, `s_${String(k).padStart(2, '0')}.jpg`), b));
    const r = spawnSync('ffmpeg', ['-v', 'error', '-y', '-framerate', '1', '-i', path.join(subDir, 's_%02d.jpg'), '-frames:v', String(subs.length), '-vf', `tmix=frames=${subs.length},select=eq(n\\,${subs.length - 1})`, '-frames:v', '1', '-q:v', '1', '-update', '1', out]);
    if (r.status !== 0) throw new Error('blend failed: ' + r.stderr);
    for (let k = 0; k < subs.length; k++) fs.rmSync(path.join(subDir, `s_${String(k).padStart(2, '0')}.jpg`));
  }
  if (f % 60 === 0) console.log(`frame ${f}/${frames}  ${shots} shots  ${((Date.now() - t0) / 1000).toFixed(0)}s`);
}
console.log(`done: ${frames} frames in ${((Date.now() - t0) / 1000).toFixed(0)}s`);
ws.close(); chrome.kill(); await sleep(400); try { fs.rmSync(profile, { recursive: true, force: true }); } catch {}
process.exit(0);

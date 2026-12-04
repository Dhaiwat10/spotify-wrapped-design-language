// Local-only photo intake for the film. Serves the upload page and saves each photo as photos/<slot>.jpg.
// Every upload is re-encoded to JPEG (longest side 1600 px) with macOS `sips`; photos/manifest.json lists what is there.
// usage: node photo-server.mjs [port=8767]      (listens on 127.0.0.1 only)
import http from 'node:http';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const DIR = path.join(HERE, 'photos'), MANIFEST = path.join(DIR, 'manifest.json');
const PORT = +(process.argv[2] || 8767), MAX = 40 * 1024 * 1024;
fs.mkdirSync(DIR, { recursive: true });

const slug = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const ARTISTS = [
  ['Laufey', 'Close-up: the card the film lands on'],
  ['Kendrick Lamar', 'Close-up: card in the opening row'],
  ['Ali Sethi', 'Wide shot only'],
  ['The Weeknd', 'Wide shot only'],
  ['Bad Bunny', 'Wide shot only']
];
const SONGS = [
  ['From the Start', 'Laufey', 'Close-up: next to the opening frame'],
  ['Blinding Lights', 'The Weeknd', 'Close-up: the 2019 screen and a song screen'],
  ['DtMF', 'Bad Bunny', 'Close-up: last stretch of the film'],
  ['Not Like Us', 'Kendrick Lamar', 'Wide shot only'],
  ['Pasoori', 'Ali Sethi', 'Wide shot only'],
  ['Starboy', 'The Weeknd', 'Wide shot only (2016)'],
  ['HUMBLE.', 'Kendrick Lamar', 'Wide shot only (2017)'],
  ['Dákiti', 'Bad Bunny', 'Wide shot only (2020)'],
  ['Yonaguni', 'Bad Bunny', 'Wide shot only (2021)'],
  ['All the Stars', 'Kendrick Lamar', 'Website only (2018)']
];
const SLOTS = [
  ...ARTISTS.map(([name, where]) => ({ id: 'artist-' + slug(name), kind: 'artist', name, sub: 'Artist photo', where })),
  ...SONGS.map(([name, by, where]) => ({ id: 'song-' + slug(name), kind: 'song', name, sub: by, where }))
];
const IDS = new Set(SLOTS.map(s => s.id));
const EXT = { 'image/jpeg': 'jpg', 'image/png': 'png', 'image/webp': 'webp', 'image/heic': 'heic', 'image/heif': 'heic', 'image/avif': 'avif', 'image/gif': 'gif', 'image/tiff': 'tiff' };

const readManifest = () => { try { return JSON.parse(fs.readFileSync(MANIFEST, 'utf8')); } catch { return {}; } };
const writeManifest = m => fs.writeFileSync(MANIFEST, JSON.stringify(m, null, 1));
{ const m = readManifest(); for (const k of Object.keys(m)) if (!IDS.has(k) || !fs.existsSync(path.join(DIR, k + '.jpg'))) delete m[k]; writeManifest(m); }

const json = (res, code, body) => { res.writeHead(code, { 'content-type': 'application/json', 'cache-control': 'no-store' }); res.end(JSON.stringify(body)); };
const body = (req, limit) => new Promise((ok, no) => {
  const parts = []; let n = 0;
  req.on('data', c => { n += c.length; if (n > limit) { no(new Error('That file is over 40 MB.')); req.destroy(); } else parts.push(c); });
  req.on('end', () => ok(Buffer.concat(parts))); req.on('error', no);
});

http.createServer(async (req, res) => {
  try {
    const u = new URL(req.url, 'http://x'), slot = u.searchParams.get('slot');
    // only this page may write: a request sent from another site carries that site's Origin
    if (req.method !== 'GET') {
      const o = req.headers.origin;
      if (o && o !== `http://localhost:${PORT}` && o !== `http://127.0.0.1:${PORT}`) return json(res, 403, { error: 'Not allowed from another site.' });
      if (!IDS.has(slot)) return json(res, 400, { error: 'Unknown slot.' });
    }
    if (req.method === 'GET' && u.pathname === '/') { res.writeHead(200, { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store' }); return res.end(fs.readFileSync(path.join(HERE, 'photo-upload.html'))); }
    if (req.method === 'GET' && u.pathname === '/api/state') return json(res, 200, { slots: SLOTS, photos: readManifest() });
    if (req.method === 'GET' && u.pathname.startsWith('/photos/')) {
      const id = path.basename(u.pathname, '.jpg');
      if (!IDS.has(id) || !fs.existsSync(path.join(DIR, id + '.jpg'))) { res.writeHead(404); return res.end(); }
      res.writeHead(200, { 'content-type': 'image/jpeg', 'cache-control': 'no-store' }); return res.end(fs.readFileSync(path.join(DIR, id + '.jpg')));
    }
    if (req.method === 'POST' && u.pathname === '/api/upload') {
      const ext = EXT[(req.headers['content-type'] || '').split(';')[0].trim()];
      if (!ext) return json(res, 415, { error: 'That is not an image this page can read (JPEG, PNG, WebP, HEIC, AVIF, GIF or TIFF).' });
      const buf = await body(req, MAX);
      const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'photo-')), src = path.join(tmp, 'in.' + ext), out = path.join(tmp, 'out.jpg');
      try {
        fs.writeFileSync(src, buf);
        const size = f => { const d = spawnSync('/usr/bin/sips', ['-g', 'pixelWidth', '-g', 'pixelHeight', f], { encoding: 'utf8' }).stdout || ''; return [+(d.match(/pixelWidth: (\d+)/) || [])[1] || 0, +(d.match(/pixelHeight: (\d+)/) || [])[1] || 0]; };
        const shrink = Math.max(...size(src)) > 1600 ? ['-Z', '1600'] : [];   // never scale a small photo up
        const r = spawnSync('/usr/bin/sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '88', ...shrink, src, '--out', out], { encoding: 'utf8' });
        if (r.status !== 0 || !fs.existsSync(out)) return json(res, 422, { error: 'Could not read that image.' });
        const [w, h] = size(out);
        fs.copyFileSync(out, path.join(DIR, slot + '.jpg'));
        const m = readManifest(), kind = slot.split('-')[0];
        m[slot] = { file: slot + '.jpg', v: Date.now(), w, h, z: 1, x: 50, y: kind === 'artist' && h > w ? 28 : 50 };   // tall portraits: start nearer the face
        writeManifest(m);
        return json(res, 200, { photos: m });
      } finally { fs.rmSync(tmp, { recursive: true, force: true }); }
    }
    if (req.method === 'POST' && u.pathname === '/api/position') {
      const m = readManifest(); if (!m[slot]) return json(res, 404, { error: 'No photo there yet.' });
      const cl = v => Math.max(0, Math.min(100, Math.round((+v || 0) * 10) / 10));
      m[slot].x = cl(u.searchParams.get('x')); m[slot].y = cl(u.searchParams.get('y'));
      m[slot].z = Math.max(1, Math.min(4, Math.round((+u.searchParams.get('z') || 1) * 100) / 100));   // zoom: 1 fills the frame
      writeManifest(m);
      return json(res, 200, { photos: m });
    }
    if (req.method === 'DELETE' && u.pathname === '/api/photo') {
      const m = readManifest(); delete m[slot]; writeManifest(m);
      fs.rmSync(path.join(DIR, slot + '.jpg'), { force: true });
      return json(res, 200, { photos: m });
    }
    res.writeHead(404); res.end();
  } catch (e) { json(res, 500, { error: e.message || 'Something went wrong.' }); }
}).listen(PORT, '127.0.0.1', () => console.log(`photo upload page: http://localhost:${PORT}/`));

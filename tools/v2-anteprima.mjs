// Anteprima locale dei modelli v2, senza database.
//   node tools/v2-anteprima.mjs [tema] [porta]
//   SUPABASE_URL=http://localhost:<porta> … e /?foto=1 per provare le foto
// Apre http://localhost:<porta>/  (lingue: ?lang=fr|en|es)
// Usa i dati di prova di tests/fixture-v2-osteria.json.
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { renderV2 } from '../engine/render.js';

const theme = process.argv[2] || 'mdc-101';
const port = Number(process.argv[3] || 8123);
const root = process.cwd();
import { V2_THEMES } from '../engine/themes.js';
const demoFile = path.join(root, 'tools/v2-demo', `${V2_THEMES[theme]?.demo}.json`);
// menu di fantasia del tipo di locale del modello (tools/v2-demo), altrimenti quello dei test
const fixture = JSON.parse(fs.readFileSync(fs.existsSync(demoFile) ? demoFile : path.join(root, 'tests/fixture-v2-osteria.json'), 'utf8'));
const TYPES = { '.css': 'text/css', '.js': 'text/javascript', '.woff2': 'font/woff2', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp' };

http.createServer((req, res) => {
  const u = new URL(req.url, 'http://x');
  if (u.pathname.startsWith('/assets/') || u.pathname === '/favicon.svg') {
    const f = path.join(root, path.normalize(u.pathname).replace(/^([/\\])+/, ''));
    if (!f.startsWith(root) || !fs.existsSync(f)) { res.statusCode = 404; return res.end(); }
    res.setHeader('Content-Type', TYPES[path.extname(f)] || 'application/octet-stream');
    return res.end(fs.readFileSync(f));
  }
  // /?foto=1: foto di prova (tinta unita) sui piatti e in copertina, per controllare l'impaginazione
  if (u.pathname.startsWith('/storage/')) {
    const f = path.join(root, 'tests', 'v2-foto-prova.jpg');
    res.setHeader('Content-Type', 'image/jpeg');
    return res.end(fs.readFileSync(f));
  }
  const data = structuredClone(fixture);
  // nome e città del locale dimostrativo del modello (modelli storici)
  if (V2_THEMES[theme]?.venue) Object.assign(data, V2_THEMES[theme].venue);
  if (u.searchParams.get('foto') && process.env.SUPABASE_URL) {
    const ph = (n) => `${process.env.SUPABASE_URL}/storage/v1/object/public/menu-photos/00000000-0000-0000-0000-000000000000/prova${n}.jpg`;
    data.info.cover = ph('cover');
    data.data.sections.forEach((s) => s.items.forEach((it, i) => { if (i % 2 === 0) it.photo = ph(`${s.id}${i}`); }));
  }
  const html = renderV2({ ...data, theme }, { theme, lang: u.searchParams.get('lang'), basePath: '/' });
  res.setHeader('Content-Type', 'text/html; charset=utf-8');
  res.end(html);
}).listen(port, () => console.log(`anteprima ${theme}: http://localhost:${port}/`));

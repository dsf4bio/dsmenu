// Test della pagina /prova/<codice> (anteprima di Lia): node --test tests/
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const MENU = { fr: JSON.parse(readFileSync(new URL('./fixture-menu-fr.json', import.meta.url))), en: JSON.parse(readFileSync(new URL('./fixture-menu-en.json', import.meta.url))) };
let reply;
const calls = [];
globalThis.fetch = async (url, opts) => { calls.push({ url: String(url), body: JSON.parse(opts.body) }); return new Response(JSON.stringify(reply()), { status: 200 }); };
const { default: handler } = await import('../api/menu.js');

async function get(path) {
  const res = { headers: {}, statusCode: 0, body: '', setHeader(k, v) { this.headers[k.toLowerCase()] = v; }, end(b) { this.body = b || ''; } };
  await handler({ url: path }, res);
  return res;
}
const preview = (lang, theme, extra = {}) => ({ state: 'preview', slug: 'prova', theme, name: 'Le Petit Bouchon', city: 'Lyon', lang,
  info: { address: '12 Rue Mercière', phone: '+33 4 78 00 00 00' }, data: MENU[lang === 'fr' ? 'fr' : 'en'], test: true,
  lead: { name: 'Le Petit Bouchon', address: '12 Rue Mercière', city: 'Lyon', postal_code: '69002', email: 'fabio@test.it', needs_mobile: false }, ...extra });
const TOKEN = 'a'.repeat(32);

test('codice non valido: 404 senza chiamare il database', async () => {
  calls.length = 0;
  const r = await get('/api/menu?lia=xyz');
  assert.equal(r.statusCode, 404);
  assert.equal(calls.length, 0);
  assert.equal(r.headers['x-robots-tag'], 'noindex, nofollow');
});

for (const theme of ['mdc-001', 'mdc-002', 'mdc-004', 'mdc-006', 'mdc-008', 'mdc-011', 'mdc-013', 'mdc-014', 'mdc-015', 'mdc-016', 'mdc-018', 'mdc-021']) {
  test(`anteprima in francese con fascia e attivazione (${theme})`, async () => {
    calls.length = 0;
    reply = () => preview('fr', theme);
    const r = await get(`/api/menu?lia=${TOKEN}`);
    assert.equal(r.statusCode, 200);
    assert.equal(calls[0].url.endsWith('/rpc/lia_preview_public'), true);
    assert.equal(calls[0].body.p_token, TOKEN);
    assert.equal(r.headers['cache-control'], 'no-store');
    const h = r.body;
    assert.match(h, /<html lang="fr"/);
    assert.match(h, /<meta name="robots" content="noindex, nofollow">/);
    assert.match(h, /window\.__LIA = /);
    assert.match(h, /\/assets\/lia-prova\.js/);
    assert.ok(h.includes('Activer gratuitement'));
    assert.ok(h.includes('32 jours offerts'));
    assert.ok(h.includes('Quenelle de brochet'), 'piatti del menu');
    assert.ok(!h.includes('ANTEPRIMA · versione'), 'niente fascia delle bozze');
    // scritte fisse tradotte
    for (const it of ['Nessun allergene dichiarato', "'Piccante'", 'Cerca nel menu', "'Glutine'", "'Frutta a guscio'"]) assert.ok(!h.includes(it), `${theme}: resta "${it}"`);
    // il nome del locale nei dati di __LIA è sicuro (niente </script>)
    assert.ok(!/__LIA = [^\n]*<\/script>[^\n]*<\/script>/.test(h));
  });
}

test('anteprima in inglese', async () => {
  reply = () => preview('en', 'mdc-021');
  const h = (await get(`/api/menu?lia=${TOKEN}`)).body;
  assert.match(h, /<html lang="en"/);
  assert.ok(h.includes('Activate for free'));
  assert.ok(h.includes('32 days free'));
  assert.ok(h.includes('Beef &amp; Guinness stew') || h.includes('Beef & Guinness stew') || h.includes('Beef \\u0026 Guinness stew'));
});

test('nome del locale con codice: reso innocuo', async () => {
  reply = () => preview('fr', 'mdc-016', { name: '</script><script>alert(1)</script>' });
  const h = (await get(`/api/menu?lia=${TOKEN}`)).body;
  assert.ok(!h.includes('<script>alert(1)</script>'));
});

test('già attivata: porta al menu vero', async () => {
  reply = () => ({ state: 'activated', slug: 'le-petit-bouchon', lang: 'fr' });
  const r = await get(`/api/menu?lia=${TOKEN}`);
  assert.equal(r.statusCode, 302);
  assert.equal(r.headers.location, '/le-petit-bouchon');
});

test('scaduta: pagina gentile nella lingua del locale', async () => {
  reply = () => ({ state: 'expired', lang: 'fr', name: 'X' });
  const r = await get(`/api/menu?lia=${TOKEN}`);
  assert.equal(r.statusCode, 410);
  assert.match(r.body, /Aperçu expiré/);
});

test('menu normale in italiano: invariato (nessuna traduzione)', async () => {
  reply = () => ({ ...preview('it', 'mdc-002'), state: 'ok', slug: 'pizzeria-test', lang: 'it' });
  const h = (await get('/api/menu?slug=pizzeria-test')).body;
  assert.ok(!h.includes('window.__LIA'));
  assert.ok(h.includes('Allergeni') || h.includes('allergeni'));
});

// ------------------------------ /stop/<codice> ------------------------------
async function call(path, method = 'GET') {
  const res = { headers: {}, statusCode: 0, body: '', setHeader(k, v) { this.headers[k.toLowerCase()] = v; }, end(b) { this.body = b || ''; } };
  await handler({ url: path, method }, res);
  return res;
}

test('disiscrizione: GET mostra solo il pulsante (niente disiscrizioni per sbaglio)', async () => {
  calls.length = 0;
  const r = await call(`/api/menu?stop=${'b'.repeat(32)}`);
  assert.equal(r.statusCode, 200);
  assert.equal(calls.length, 0);
  assert.match(r.body, /<form method="post" action="\/stop\/b{32}"/);
  assert.match(r.body, /Me désinscrire · Unsubscribe/);
  assert.equal(r.headers['cache-control'], 'no-store');
});

test('disiscrizione: POST (pulsante o un clic di Gmail) disiscrive', async () => {
  calls.length = 0;
  reply = () => ({ ok: true, lang: 'en' });
  const r = await call(`/api/menu?stop=${'b'.repeat(32)}`, 'POST');
  assert.equal(calls[0].url.endsWith('/rpc/lia_unsubscribe'), true);
  assert.equal(calls[0].body.p_token, 'b'.repeat(32));
  assert.match(r.body, /You will not receive any more emails from us/);
});

test('disiscrizione: codice non valido', async () => {
  calls.length = 0;
  const r = await call('/api/menu?stop=xyz', 'POST');
  assert.equal(r.statusCode, 404);
  assert.equal(calls.length, 0);
});

test('QR dell\'anteprima per le email: PNG che porta a /prova/<codice>, senza database', async () => {
  calls.length = 0;
  const res = { headers: {}, statusCode: 0, body: null, setHeader(k, v) { this.headers[k.toLowerCase()] = v; }, end(b) { this.body = b; } };
  await handler({ url: `/api/menu?liaqr=${TOKEN}` }, res);
  assert.equal(res.statusCode, 200);
  assert.equal(res.headers['content-type'], 'image/png');
  assert.deepEqual([...res.body.subarray(0, 8)], [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
  assert.equal(calls.length, 0);
  const bad = { headers: {}, statusCode: 0, setHeader() {}, end() {} };
  await handler({ url: '/api/menu?liaqr=xyz' }, bad);
  assert.equal(bad.statusCode, 404);
});

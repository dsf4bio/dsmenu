// Test dei modelli v2 (mdc-101 e seguenti): node --test tests/
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { runInNewContext } from 'node:vm';
import { T, UI_LANGS, ALLERGEN_KEYS, ALLERGEN_NAMES } from '../engine/i18n.js';
import { ALLERGEN_ICONS } from '../engine/icons.js';
import { V2_THEMES } from '../engine/themes.js';
import { renderV2 } from '../engine/render.js';

const FIX = JSON.parse(readFileSync(new URL('./fixture-v2-osteria.json', import.meta.url)));
const clone = () => JSON.parse(JSON.stringify(FIX));
const THEMES = Object.keys(V2_THEMES);
// solo il contenuto: senza CSS e script in linea (che contengono parole come isNaN o .preview-band)
const page = (h) => h.replace(/<style>[\s\S]*?<\/style>|<script>(?!window\.__DSM)[\s\S]*?<\/script>/g, '');

// ---------- dizionario ----------
test('ogni lingua ha tutte le scritte dell\'italiano, nessuna vuota', () => {
  const keys = Object.keys(T.it).sort();
  for (const l of UI_LANGS) {
    assert.deepEqual(Object.keys(T[l]).sort(), keys, `chiavi diverse in ${l}`);
    for (const k of keys) assert.ok(String(T[l][k]).trim(), `${l}.${k} vuota`);
  }
});

test('14 allergeni con nome in ogni lingua e icona', () => {
  assert.equal(ALLERGEN_KEYS.length, 14);
  for (const l of UI_LANGS) for (const a of ALLERGEN_KEYS) assert.ok(ALLERGEN_NAMES[l][a], `${l}.${a}`);
  for (const a of ALLERGEN_KEYS) assert.match(ALLERGEN_ICONS[a], /^<svg/);
});

test('i codici dei modelli rispettano il vincolo del database (mdc-NNN); ci sono tutti i 29', () => {
  for (const t of THEMES) assert.match(t, /^mdc-(0(0[1-9]|1\d|2[01])|1\d\d)$/);
  assert.equal(THEMES.length, 29);
});

// ---------- pagina ----------
for (const theme of THEMES) {
  for (const lang of UI_LANGS) {
    test(`${theme} in ${lang}: pagina completa e coerente`, () => {
      const h = renderV2(clone(), { theme, lang });
      assert.match(h, new RegExp(`<html lang="${lang}" data-theme="${theme}"`));
      assert.doesNotMatch(page(h), /undefined|\[object Object\]|NaN/);
      assert.match(h, /<meta name="robots" content="index, follow">/);
      // una versione per lingua, collegate tra loro per Google
      for (const l of UI_LANGS) assert.match(h, new RegExp(`hreflang="${l}" href="https://dsmenu.it/osteria-di-prova${l === 'it' ? '' : `\\?lang=${l}`}"`));
      assert.match(h, /hreflang="x-default"/);
      assert.match(h, new RegExp(`<link rel="canonical" href="https://dsmenu.it/osteria-di-prova${lang === 'it' ? '' : `\\?lang=${lang}`}">`));
      // scritte fisse nella lingua giusta
      assert.ok(h.includes(T[lang].filtersTitle));
      assert.ok(h.includes(T[lang].al.replace(/’/g, '&#39;').slice(0, 30)) || h.includes(T[lang].al.slice(0, 30)));
      assert.match(h, new RegExp(`<button type="button" class="share-open"[^>]*aria-label="${T[lang].share}"`));
      const share = h.match(/<dialog class="sheet" id="share"[\s\S]*?<\/dialog>/)[0];
      assert.deepEqual([...share.matchAll(/data-share-(facebook|whatsapp|copy)(?:\s|>)/g)].map((m) => m[1]), ['facebook', 'whatsapp', 'copy']);
      assert.ok(share.includes(T[lang].copyLink));
      const picks = h.match(/<dialog class="sheet" id="picks"[\s\S]*?<\/dialog>/)[0];
      assert.doesNotMatch(picks, /data-picks-total|Totale indicativo|Estimated total/);
      assert.doesNotMatch(h, /data-picks-sum|data-p="/);
      assert.match(h, /class="dish-p"/);
      // un solo h1, tutte le sezioni e tutti i piatti
      assert.equal(h.match(/<h1/g).length, 1);
      assert.equal(h.match(/<section class="sec"/g).length, 5);
      assert.equal(h.match(/<li class="dish/g).length, 18);
    });
  }
}

test('traduzione del piatto se c\'è, altrimenti originale segnato come italiano', () => {
  const h = renderV2(clone(), { theme: THEMES[0], lang: 'en' });
  assert.match(h, /aria-haspopup="dialog">Tagliatelle with ragù</);
  assert.match(h, /aria-haspopup="dialog" lang="it">Alici marinate</);
  assert.match(h, /<p class="dish-d" lang="it">Agrumi/);
  assert.match(h, /<h2 id="s-antipasti-t">Starters<\/h2>/);
});

test('lingua del menu = lingua del cliente; ?lang sconosciuta ignorata', () => {
  const r = clone(); r.lang = 'fr';
  assert.match(renderV2(r, { theme: THEMES[0] }), /<html lang="fr"/);
  assert.match(renderV2(r, { theme: THEMES[0], lang: 'xx' }), /<html lang="fr"/);
  r.lang = 'de';
  assert.match(renderV2(r, { theme: THEMES[0] }), /<html lang="en"/);
});

test('prezzi nel formato di ogni lingua', () => {
  assert.match(renderV2(clone(), { theme: THEMES[0], lang: 'it' }), /<data value="18">18,00 €<\/data>/);
  assert.match(renderV2(clone(), { theme: THEMES[0], lang: 'en' }), /<data value="18">€18\.00<\/data>/);
});

test('testi del locale sempre resi innocui', () => {
  const r = clone();
  r.name = '<script>alert(1)</script>';
  r.data.sections[0].items[0].name = '"><img src=x onerror=alert(1)>';
  r.data.sections[0].items[0].description = '</p><script>x</script>';
  r.info.tagline = '<b>ciao</b>';
  const h = renderV2(r, { theme: THEMES[0] });
  assert.doesNotMatch(h, /<script>alert|<img src=x|<script>x<\/script>|<b>ciao<\/b>/);
  // l'unico script in linea con dati è __DSM, senza "<" non codificati
  const data = h.match(/window\.__DSM=(.*?);<\/script>/)[1];
  assert.doesNotMatch(data, /</);
});

test('piatto esaurito: niente "+" per sceglierlo, prezzo barrato dal tema', () => {
  const h = renderV2(clone(), { theme: THEMES[0] });
  const so = h.match(/<li class="dish is-so"[\s\S]*?<\/li>\n/)[0];
  assert.doesNotMatch(so, /dish-add/);
  assert.match(so, /Esaurito/);
});

test('dati per i filtri: allergeni, dieta e testo di ricerca senza accenti', () => {
  const h = renderV2(clone(), { theme: THEMES[0] });
  assert.match(h, /id="d-s-dolci-d3" data-al="" data-diet="vegan"/);
  assert.match(h, /id="d-s-secondi-s4" data-al="solfiti sedano" data-hot/);
  assert.match(h, /data-q="tagliatelle al ragu ragu bianco/);
});

test('sezione con orario: fascia oraria visibile e dati per "ora in servizio"', () => {
  const h = renderV2(clone(), { theme: THEMES[0] });
  assert.match(h, /id="s-secondi" aria-labelledby="s-secondi-t" data-from="19" data-to="23"/);
  assert.match(h, /<time>19:00<\/time>–<time>23:00<\/time>/);
});

test('percorso dopo la sezione indicata, con titolo tradotto o originale', () => {
  const en = renderV2(clone(), { theme: THEMES[0], lang: 'en' });
  assert.ok(en.indexOf('id="tasting-t">Sunday lunch') > en.indexOf('id="s-primi"'));
  assert.ok(en.indexOf('id="tasting-t"') < en.indexOf('id="s-secondi"'));
  assert.match(renderV2(clone(), { theme: THEMES[0], lang: 'es' }), /id="tasting-t" lang="it">Il pranzo della domenica/);
});

test('anteprima: non indicizzata, senza canonical, con fascia; senza fascia se richiesto', () => {
  const h = renderV2(clone(), { theme: THEMES[0], preview: true, basePath: '/anteprima/abc' });
  assert.match(h, /content="noindex, nofollow"/);
  assert.doesNotMatch(h, /rel="canonical"|hreflang="x-default"/);
  assert.match(h, /ANTEPRIMA · versione 3/);
  assert.match(h, /href="\/anteprima\/abc\?lang=fr"/);
  assert.doesNotMatch(page(renderV2(clone(), { theme: THEMES[0], preview: true, band: false })), /preview-band/);
});

test('condivisione: URL corrente, copia e ripiego quando gli appunti non sono disponibili', async () => {
  const element = () => ({
    hidden: true, textContent: '', listeners: {},
    addEventListener(type, fn) { this.listeners[type] = fn; },
    focus() { this.focused = true; }, select() { this.selected = true; },
  });
  const open = element(), dialog = element(), facebook = element(), whatsapp = element();
  const copy = element(), status = element(), input = element();
  dialog.showModal = () => { dialog.open = true; };
  const inside = { '[data-share-facebook]': facebook, '[data-share-whatsapp]': whatsapp,
    '[data-share-copy]': copy, '[data-share-status]': status, '[data-share-link]': input };
  dialog.querySelector = (s) => inside[s] || null;
  dialog.querySelectorAll = () => [];
  const doc = {
    documentElement: { classList: { add() {}, remove() {} } },
    querySelector: (s) => ({ '[data-share-open]': open, '#share': dialog })[s] || null,
    querySelectorAll: (s) => s === 'dialog' ? [dialog] : [],
    addEventListener() {}, getElementById() { return null; },
  };
  const url = 'https://example.test/anteprima/segreta?lang=fr&tema=mdc-101';
  let copied;
  const navigator = { clipboard: { writeText: async (v) => { copied = v; } } };
  const window = { __DSM: { t: T.fr }, matchMedia: null };
  window.self = window.top = window;
  runInNewContext(readFileSync(new URL('../assets/v2/menu.js', import.meta.url), 'utf8'), {
    document: doc, window, navigator, location: { href: `${url}#menu` }, URL,
    localStorage: { getItem() { return null; }, setItem() {} }, addEventListener() {}, Intl,
  });
  assert.equal(open.hidden, false);
  assert.equal(new URL(facebook.href).searchParams.get('u'), url);
  assert.equal(new URL(whatsapp.href).searchParams.get('text'), url);
  open.listeners.click();
  assert.equal(dialog.open, true);
  copy.listeners.click();
  await new Promise(setImmediate);
  assert.equal(copied, url);
  assert.equal(status.textContent, T.fr.linkCopied);
  navigator.clipboard.writeText = async () => { throw new Error('denied'); };
  copy.listeners.click();
  await new Promise(setImmediate);
  assert.equal(status.textContent, T.fr.copyFailed);
  assert.equal(input.hidden, false);
  assert.equal(input.value, url);
  assert.equal(input.selected, true);
});

test('demo: testi di condivisione nella lingua del sito senza cambiare la lingua del menu', () => {
  const shareText = { share: 'Speisekarte teilen', copyLink: 'Link kopieren', linkCopied: 'Link kopiert', copyFailed: 'Fehler' };
  const h = renderV2(clone(), { theme: THEMES[0], lang: 'en', shareText, sharePath: '/de/mdc-101' });
  assert.match(h, /<html lang="en"/);
  assert.match(h, /aria-label="Speisekarte teilen"/);
  assert.match(h, />Link kopieren<\/span>/);
  assert.match(h, /"linkCopied":"Link kopiert"/);
  assert.match(h, /"sharePath":"\/de\/mdc-101"/);
});

test('etichette tradotte se ci sono; segno "new" dell\'editor = Novità', () => {
  const r = clone();
  r.data.sections[0].items[0].i18n.en.labels = ['To share'];
  r.data.sections[1].items[0].new = true;
  const h = renderV2(r, { theme: THEMES[0], lang: 'en' });
  assert.match(h, /<span class="tag tag-lb">To share<\/span>/);
  assert.match(h.match(/id="d-s-primi-p1"[\s\S]*?<\/li>/)[0], /f-novita">New</);
  assert.match(renderV2(clone(), { theme: THEMES[0], lang: 'fr' }), /<span class="tag tag-lb" lang="it">Da dividere<\/span>/);
});

test('menu minimo (solo nome e un piatto senza dati facoltativi)', () => {
  const h = renderV2({ slug: 'x', name: 'Bar', lang: 'it', data: { sections: [{ title: 'Caffè', items: [{ name: 'Espresso' }] }] } }, { theme: THEMES[0] });
  assert.match(h, /Espresso/);
  assert.doesNotMatch(page(h), /undefined|NaN|class="note"|class="tasting"|dish-p/);
});

// ---------- dalla richiesta alla pagina (api/menu.js) ----------
let reply;
globalThis.fetch = async () => new Response(JSON.stringify(reply()), { status: 200 });
const { default: handler } = await import('../api/menu.js');
async function get(p) {
  const res = { headers: {}, statusCode: 0, body: '', setHeader(k, v) { this.headers[k.toLowerCase()] = v; }, end(b) { this.body = b || ''; } };
  await handler({ url: p }, res);
  return res;
}

test('/<slug>?lang=en con un modello v2: pagina in inglese, dati strutturati e conteggio visite', async () => {
  reply = () => ({ ...clone(), state: 'ok' });
  const r = await get('/api/menu?slug=osteria-di-prova&lang=en');
  assert.equal(r.statusCode, 200);
  assert.match(r.body, /<html lang="en" data-theme="mdc-101"/);
  assert.match(r.body, /application\/ld\+json/);
  assert.match(r.body, /menu_view_hit/);
  assert.match(r.headers['cache-control'], /s-maxage=60/);
});

test('menu in pausa con un modello v2: avviso sopra il menu, non indicizzato', async () => {
  reply = () => ({ ...clone(), state: 'paused' });
  const r = await get('/api/menu?slug=osteria-di-prova');
  assert.match(r.body, /id="dsm-pause"/);
  assert.match(r.body, /noindex, nofollow/);
  assert.doesNotMatch(r.body, /rel="canonical"/);
});

test('anteprima di Lia con un modello v2: niente fascia ANTEPRIMA, sì attivazione', async () => {
  reply = () => ({ ...clone(), state: 'preview', lead: {}, test: false });
  const r = await get(`/api/menu?lia=${'b'.repeat(32)}&lang=fr`);
  assert.equal(r.statusCode, 200);
  assert.match(r.body, /<html lang="fr"/);
  assert.doesNotMatch(page(r.body), /preview-band/);
  assert.match(r.body, /lia-prova\.js/);
  assert.match(r.body, /href="\/prova\/b{32}\?lang=en"/);
});

test('anche i 21 modelli storici passano dal motore v2 (stessi codici)', async () => {
  reply = () => ({ ...clone(), theme: 'mdc-005', state: 'ok' });
  const r = await get('/api/menu?slug=osteria-di-prova&lang=fr');
  assert.equal(r.statusCode, 200);
  assert.match(r.body, /<html lang="fr" data-theme="mdc-005"/);
});

test('nome del locale adattato allo schermo in tutti i modelli (vecchi e v2)', async () => {
  for (const theme of ['mdc-001', 'mdc-013', 'mdc-021', ...THEMES]) {
    reply = () => ({ ...clone(), theme, state: 'ok' });
    const r = await get('/api/menu?slug=osteria-di-prova');
    assert.equal(r.statusCode, 200, theme);
    assert.match(r.body, /window\.dsmFitTitle = fit/, theme);
  }
});

test('colore del locale: accento regolato sul contrasto dello sfondo', () => {
  const r = clone(); r.info.color = '#ffd400';
  const h = renderV2(r, { theme: 'mdc-101' });
  const m = h.match(/<style>:root\{--accent:(#[0-9a-f]{6});--on-accent:(#[0-9a-f]{6})\}<\/style>/);
  assert.ok(m, 'colore inserito');
  assert.notEqual(m[1], '#ffd400', 'giallo scurito per leggersi sulla carta');
  r.info.color = 'rosso" onload="x';
  assert.doesNotMatch(renderV2(r, { theme: 'mdc-101' }), /<style>:root\{--accent:/);
});

test('anteprima nel gestionale: ?tema= cambia modello, ?colore= prova il colore del locale (no = quello del modello)', async () => {
  reply = () => ({ ...clone(), state: 'preview', info: { ...clone().info, color: '#1d5a34' } });
  const tok = 'c'.repeat(36);
  let r = await get(`/api/menu?preview=${tok}&tema=mdc-102&colore=1e4fa8`);
  assert.equal(r.statusCode, 200);
  assert.match(r.body, /data-theme="mdc-102"/);
  assert.match(r.body, /<style>:root\{--accent:#[0-9a-f]{6};--on-accent:#(ffffff|111111)\}<\/style>/);
  assert.doesNotMatch(r.body, /--accent:#1d5a34/);
  r = await get(`/api/menu?preview=${tok}&colore=no`);
  assert.doesNotMatch(r.body, /<style>:root\{--accent/);
  r = await get(`/api/menu?preview=${tok}&colore=%3Cscript%3E`);
  assert.match(r.body, /<style>:root\{--accent:/);   // valore non valido: resta il colore salvato
  assert.doesNotMatch(r.body, /%3Cscript|<script>alert/);
});

test('colore del locale: testo leggibile sullo sfondo con margine, testo sopra il colore leggibile (anche usato come fondo)', async () => {
  const { brandColors, contrast } = await import('../engine/color.js');
  for (const bg of ['#ffffff', '#f2ece1', '#0e1118', '#1d1915', '#ffd84a']) {
    for (const c of ['#1e4fa8', '#b07a12', '#c8102e', '#ffd84a', '#777777', '#00ff00']) {
      const b = brandColors(c, bg);
      assert.ok(contrast(b.accent, bg) >= 5, `${c} su ${bg}: ${contrast(b.accent, bg)}`);
      assert.ok(contrast(b.accent, b.onAccent) >= 4.5, `${c} su ${bg}: testo sopra ${contrast(b.accent, b.onAccent)}`);
      const f = brandColors(c, bg, { fill: true });
      assert.ok(contrast(f.accent, f.onAccent) >= 4.5);
    }
  }
  assert.equal(brandColors('rosso', '#fff'), null);
});

test('illustrazioni: scelta dal nome, dalla sezione o nell\'editor; solo nei modelli illustrati', async () => {
  const { iconFor, foodIcon, FOOD_ICON_KEYS } = await import('../engine/icons-food.js');
  assert.ok(FOOD_ICON_KEYS.length >= 40);
  assert.equal(iconFor({ name: 'Petto di pollo alla griglia' }, 'Secondi'), 'petto-pollo');
  assert.equal(iconFor({ name: 'Coscia di pollo fritta' }, 'Secondi'), 'pollo');
  // prodotti aggiunti a dicembre 2026: ognuno prende la sua icona senza toglierla agli altri
  for (const [name, sec, key] of [
    ['Trancio di salmone', 'Secondi', 'salmone'],
    ['Sautè di vongole', 'Antipasti', 'vongole'],
    ['Spaghetti alle vongole', 'Primi', 'spaghetti'],
    ['Astice alla catalana', 'Secondi', 'aragosta'],
    ['Calamari fritti', 'Fritti', 'fritti'],
    ['Calamari alla griglia', 'Secondi', 'calamaro'],
    ['Costine BBQ', 'Grill', 'costine'],
    ['Tacos al pastor', 'Messico', 'taco'],
    ['Nachos', 'Starter', 'nachos'],
    ['Poke salmone', 'Bowl', 'poke'],
    ['Yogurt bowl', 'Brunch', 'yogurt'],
    ['Hummus', 'Antipasti', 'hummus'],
    ['Pollo al curry', 'Secondi', 'curry'],
    ['Currywurst', 'Street food', 'salsiccia'],
    ['Bao di maiale', 'Street food', 'bao'],
    ['Focaccia genovese', 'Forno', 'focaccia'],
    ['Olive taggiasche', 'Aperitivo', 'olive'],
    ['Olive ascolane', 'Fritti', 'fritti'],
    ['Funghi trifolati', 'Contorni', 'funghi'],
    ['Pizza funghi', 'Pizze', 'pizza'],
    ['Carciofi alla romana', 'Contorni', 'carciofo'],
    ['Verdure grigliate', 'Contorni', 'verdure'],
    ['Patate al forno', 'Contorni', 'patate'],
    ['Patate fritte', 'Contorni', 'patatine'],
    ['Pancake', 'Brunch', 'pancake'],
    ['Waffle con gelato', 'Dolci', 'waffle'],
    ['Cheesecake', 'Dolci', 'cheesecake'],
    ['Panna cotta', 'Dolci', 'panna-cotta'],
    ['Crostata di albicocche', 'Dolci', 'crostata'],
    ['Cioccolata calda', 'Caffetteria', 'americano'],
    ['Cioccolatini', 'Dolci', 'cioccolato'],
    ['Macedonia di frutta', 'Dolci', 'frutta'],
    ['Spremuta di arance', 'Bevande', 'spremuta'],
    ['Frullato di fragole', 'Bevande', 'frullato'],
    ['Tè freddo alla pesca', 'Bevande', 'te-freddo'],
    ['Amaro del Capo', 'Digestivi', 'liquore'],
    ['Analcolico alla frutta', 'Bevande', 'bibita'],
  ]) assert.equal(iconFor({ name }, sec), key, name);
  assert.equal(iconFor({ name: 'Dürüm pollo' }), 'kebab');
  assert.equal(iconFor({ name: 'Margherita' }), 'pizza');
  assert.equal(iconFor({ name: 'Plin al sugo d’arrosto', description: 'Ravioli pizzicati a mano' }), 'ravioli');
  // cucine italiana, francese, giapponese e irlandese: ogni piatto tipico ha la sua illustrazione
  for (const [n, k] of [['Lasagne alla bolognese', 'lasagna'], ['Tiramisù della casa', 'tiramisu'], ['Arancini al ragù', 'arancino'],
    ['Tagliere di salumi', 'salumi'], ['Tagliere di formaggi', 'formaggi'], ['Coq au vin', 'cocotte'], ['Moules-frites', 'cozze'],
    ['Croque-monsieur', 'croque'], ['Crème brûlée', 'creme-brulee'], ['Ebi tempura', 'tempura'], ['Katsudon', 'donburi'],
    ['Ravioli al vapore', 'gyoza'], ['Fish and chips', 'fish-chips'], ['Beef and Guinness stew', 'cocotte'], ['Guinness', 'stout'],
    ['Whiskey sour', 'cocktail'], ['Jameson whiskey', 'whisky'], ['Pizza salsiccia e friarielli', 'pizza']]) assert.equal(iconFor({ name: n }), k, n);
  assert.equal(iconFor({ name: 'Wurstel e patatine' }, 'Pizze rosse'), 'pizza');
  // revisione delle illustrazioni: acqua, vino, caffè, carni, polpo
  for (const [n, k] of [['Acqua naturale 75 cl', 'acqua'], ['Acqua microfiltrata al bicchiere', 'bicchiere-acqua'], ['Tagliata di manzo', 'fetta'],
    ['Vitello tonnato', 'fetta'], ['Fiorentina', 'bistecca'], ['Polpo alla griglia', 'polpo'], ['Polpette al sugo', 'polpette'], ['Calice di Chianti', 'vino'],
    ['Pinot grigio', 'vino-bianco'], ['Espresso', 'caffe'], ['Cappuccino', 'americano'], ['Prosecco', 'bollicine']]) assert.equal(iconFor({ name: n }), k, n);
  assert.ok(foodIcon('spina').startsWith('<svg'), 'chiave tolta ma ancora disegnata nei menu già salvati');
  assert.ok(!FOOD_ICON_KEYS.includes('spina'));
  assert.equal(iconFor({ name: 'Patatine fritte' }, 'Contorni', 'cloche', 'pizza'), 'patatine');
  assert.equal(iconFor({ name: 'Luppolo Ribelle', description: 'amaro deciso' }, 'Alla spina'), 'birra');   // la birra è il boccale
  assert.equal(iconFor({ name: 'Tonno, pomodoro e cipolla' }, 'Piadine classiche'), 'piadina');           // la forma, non la farcitura
  assert.equal(iconFor({ name: 'Chicken Crunch', description: 'Pollo fritto' }, 'Burger'), 'burger');
  assert.equal(iconFor({ name: 'Stinco alla birra' }, 'Dalla cucina'), 'carne');
  assert.equal(iconFor({ name: 'Babà al rum' }, 'Dolci'), 'torta');
  const { menuKind } = await import('../engine/icons-food.js');
  const pizze = { title: 'Pizze', items: ['Marinara', 'Margherita', 'Diavola', 'Capricciosa'].map((name) => ({ name })) };
  const kind = menuKind([pizze, { title: 'Le speciali', items: [{ name: 'Zucca e guanciale' }] }]);
  assert.equal(kind, 'pizza');
  assert.equal(iconFor({ name: 'Zucca e guanciale' }, 'Le speciali', 'cloche', kind), 'pizza');   // in pizzeria: la pizza
  assert.equal(iconFor({ name: 'Birra artigianale' }, 'Da bere', 'cloche', kind), 'birra');
  assert.equal(iconFor({ name: 'Qualcosa di nuovo' }, 'Antipasti'), 'cloche');
  assert.equal(iconFor({ name: 'Margherita', icon: 'gelato' }), 'gelato');
  assert.equal(iconFor({ name: 'Margherita', icon: 'none' }), '');
  assert.equal(iconFor({ name: 'Margherita', icon: '<script>' }), 'pizza');
  assert.equal(foodIcon('inesistente'), '');
  const d = clone();
  const withIcons = renderV2(d, { theme: 'mdc-114', lang: 'it' });
  assert.match(withIcons, /<span class="dish-ic" aria-hidden="true"><svg class="fi"/);
  assert.match(withIcons, /<p class="sd-ic"|sd-ic/);
  const without = renderV2(clone(), { theme: 'mdc-101', lang: 'it' });
  assert.doesNotMatch(without, /class="dish-ic"/);
});

test('logo d\'esempio solo dalle pagine dimostrative e solo da /assets/loghi; social nell\'ordine Instagram, Facebook, WhatsApp', () => {
  const d = clone();
  d.info = { ...d.info, instagram: 'https://instagram.com/x', facebook: 'https://facebook.com/x', whatsapp: '+39 333 1234567' };
  const h = renderV2(d, { theme: 'mdc-107', lang: 'it', demoLogo: '/assets/loghi/mdc-107.svg' });
  assert.match(h, /<img class="mast-logo" src="\/assets\/loghi\/mdc-107\.svg"/);
  assert.doesNotMatch(renderV2(clone(), { theme: 'mdc-107', lang: 'it', demoLogo: 'https://evil.example/x.svg' }), /<img class="mast-logo"/);
  assert.doesNotMatch(renderV2(clone(), { theme: 'mdc-107', lang: 'it' }), /<img class="mast-logo"/);
  const soc = h.match(/<nav class="foot-soc"[\s\S]*?<\/nav>/)[0];
  const order = [...soc.matchAll(/<a [^>]*aria-label="(\w+)"/g)].map((m) => m[1]);
  assert.deepEqual(order, ['Instagram', 'Facebook', 'WhatsApp']);
});

test('piatti solo testo e niente copertina: foto, disegni ed emoji salvati nei dati non compaiono', () => {
  const d = clone();
  const ph = 'https://xzhbyxvlrxemujrqatbl.supabase.co/storage/v1/object/public/menu-photos/00000000-0000-0000-0000-000000000000/abcdefgh.jpg';
  d.info = { ...d.info, cover: ph, logo: ph };
  d.data.sections[0].items[0] = { ...d.data.sections[0].items[0], photo: ph, emoji: '🍕' };
  for (const theme of THEMES) {
    const h = renderV2(structuredClone(d), { theme });
    assert.doesNotMatch(h, /dish-ph|dish-art|mast-cover|piatti\.js|🍕/, theme);
    assert.equal((h.match(new RegExp(ph.replace(/[.?/]/g, '\\$&'), 'g')) || []).length, 1, `${theme}: solo il logo`);
    assert.match(h, /class="mast-logo"/);
  }
});

test('modelli tolti: i menu che li usavano si vedono con il modello più vicino', async () => {
  const { themeFor, TOLTI, isV2 } = await import('../engine/themes.js');
  for (const [old, nuovo] of Object.entries(TOLTI)) { assert.equal(isV2(old), false, old); assert.equal(isV2(nuovo), true, nuovo); assert.equal(themeFor(old), nuovo); }
  assert.equal(themeFor('mdc-999'), 'mdc-101');
  reply = () => ({ ...clone(), theme: 'mdc-008', state: 'ok' });
  const r = await get('/api/menu?slug=osteria-di-prova');
  assert.match(r.body, /data-theme="mdc-102"/);
});

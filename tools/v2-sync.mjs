// =====================================================================
// Porta i modelli v2 (engine/themes.js + tools/v2-catalog.mjs) su
// dsfabio.com e nel gestionale. Si lancia dalla cartella di dsmenu:
//   node tools/v2-sync.mjs ../dsfabio ../gestionale-assistenza
// Rilanciarlo è sicuro: ogni volta riscrive le stesse parti.
//
// dsfabio:
//   <codice>.html e <lingua>/<codice>.html  pagine dimostrative (6 lingue del sito;
//        menu in it/fr/en/es, sulle pagine de e pt in inglese; dati di fantasia tradotti)
//   modelli.html     schede dei modelli v2 (tra i commenti "modelli v2"), elenco per Google, numero dei modelli
//   index.html       numero dei modelli
//   attiva.html      voci dei modelli v2 nell'elenco THEMES (tra i commenti "modelli v2")
//   tools/i18n/*.json  traduzioni dei testi nuovi (poi: python3 tools/i18n.py build)
//   assets/fonts/v2-*  caratteri dei modelli
// gestionale:
//   assets/js/menu.js       voci THEMES dei modelli v2
//   assets/js/menu-qr.js    colori dei QR
//   modulo-sito/attiva.html stesse voci della pagina Attiva
//   assets/js/icons-food.js illustrazioni dei piatti per l'editor del menu
//   assets/js/icon-rules.js regole per scegliere l'illustrazione (le usano anche Lia, Robert e menu-ai)
//   assets/anteprime/<codice>.jpg  miniature (copiate da dsfabio, se ci sono)
// =====================================================================
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { renderV2 } from '../engine/render.js';
import { V2_THEMES } from '../engine/themes.js';
import { CATALOG, GROUP_LABEL } from './v2-catalog.mjs';

const root = process.cwd();
const fab = path.resolve(process.argv[2] || '../dsfabio');
const gest = path.resolve(process.argv[3] || '../gestionale-assistenza');
if (!fs.existsSync(path.join(fab, 'attiva.html'))) throw new Error(`${fab} non sembra la cartella di dsfabio`);
const read = (f) => fs.readFileSync(f, 'utf8');
const write = (f, s) => { if (!fs.existsSync(f) || read(f) !== s) { fs.writeFileSync(f, s); console.log('aggiornato', path.relative(path.dirname(root), f)); } };
const CODES = Object.keys(V2_THEMES).filter((c) => CATALOG[c]);
const SITE_LANGS = ['it', 'en', 'es', 'pt', 'de', 'fr'];
const THUMB_V = '20261212d';   // da cambiare quando si rifanno le miniature
const escA = (v) => String(v).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const escJ = (v) => String(v).replace(/\\/g, '\\\\').replace(/'/g, "\\'");

// ---------------------------------------------------------------- dati di fantasia
function demoData(code) {
  const key = V2_THEMES[code].demo;
  const file = path.join(root, 'tools/v2-demo', `${key}.json`);
  if (fs.existsSync(file)) return JSON.parse(read(file));
  // osteria: i dati dei test, completati con tutte le traduzioni
  const d = JSON.parse(read(path.join(root, 'tests/fixture-v2-osteria.json')));
  delete d._nota;
  const patch = JSON.parse(read(path.join(root, 'tools/v2-demo/osteria-traduzioni.json')));
  const merge = (o, add) => { if (!add) return; o.i18n = o.i18n || {}; for (const [l, v] of Object.entries(add)) o.i18n[l] = { ...(o.i18n[l] || {}), ...v }; };
  for (const s of d.data.sections) { merge(s, patch.sections[s.id]); for (const it of s.items) merge(it, patch.items[it.id]); }
  merge(d.info, patch.info); merge(d.data.extras.tasting, patch.tasting); merge(d.data.extras, patch.extras);
  return d;
}

// ---------------------------------------------------------------- pagine dimostrative
const SITE = {
  it: { title: 'Modello di menu digitale (esempio)', band: 'MODELLO DIMOSTRATIVO · piatti, prezzi e dati sono di fantasia', locale: 'it_IT', cta: 'Provalo dal telefono, 32 giorni gratis.' },
  en: { title: 'Digital menu template (example)', band: 'DEMO TEMPLATE · dishes, prices and details are fictional', locale: 'en_GB', cta: 'Try it on your phone, 32 days free.' },
  es: { title: 'Plantilla de menú digital (ejemplo)', band: 'PLANTILLA DE DEMOSTRACIÓN · platos, precios y datos son ficticios', locale: 'es_ES', cta: 'Pruébala en el móvil, 32 días gratis.' },
  pt: { title: 'Modelo de menu digital (exemplo)', band: 'MODELO DE DEMONSTRAÇÃO · pratos, preços e dados são fictícios', locale: 'pt_PT', cta: 'Experimente no telemóvel, 32 dias grátis.' },
  de: { title: 'Vorlage für digitale Speisekarte (Beispiel)', band: 'DEMO-VORLAGE · Gerichte, Preise und Daten sind frei erfunden', locale: 'de_DE', cta: 'Probier sie am Handy aus, 32 Tage gratis.' },
  fr: { title: 'Modèle de menu digital (exemple)', band: 'MODÈLE DE DÉMONSTRATION · plats, prix et informations sont fictifs', locale: 'fr_FR', cta: 'Essayez-le sur votre téléphone, 32 jours gratuits.' },
};
const MENU_LANG = { it: 'it', fr: 'fr', en: 'en', es: 'es', de: 'en', pt: 'en' };
const SHARE_TEXT = {
  de: { share: 'Speisekarte teilen', copyLink: 'Link kopieren', linkCopied: 'Link kopiert',
    copyFailed: 'Automatisches Kopieren nicht möglich. Link auswählen und kopieren.' },
  pt: { share: 'Partilhar o menu', copyLink: 'Copiar ligação', linkCopied: 'Ligação copiada',
    copyFailed: 'Não foi possível copiar automaticamente. Selecione e copie a ligação.' },
};
const page = (code, l) => (l === 'it' ? `/${code}` : `/${l}/${code}`);
const abs = (code, l) => `https://dsfabio.com${page(code, l)}`;

for (const code of CODES) {
  const theme = V2_THEMES[code], cat = CATALOG[code], demo = demoData(code);
  // sotto ogni menu dimostrativo: Instagram, Facebook e WhatsApp
  demo.info = { instagram: 'https://instagram.com/example', facebook: 'https://facebook.com/example', whatsapp: '+39 000 000 0000', ...(demo.info || {}) };
  for (const l of SITE_LANGS) {
    const S = SITE[l];
    let h = renderV2({ ...structuredClone(demo), ...(theme.venue || {}), slug: code, theme: code }, { theme: code, lang: MENU_LANG[l], basePath: '/x', demoLogo: theme.logo, shareText: SHARE_TEXT[l], sharePath: page(code, l) });
    for (const ml of ['it', 'fr', 'en', 'es']) h = h.split(`href="/x${ml === 'it' ? '' : `?lang=${ml}`}"`).join(`href="${page(code, ml)}"`);
    h = h.replace(/"langUrls":\{[^}]*\}/, `"langUrls":${JSON.stringify(Object.fromEntries(['it', 'fr', 'en', 'es'].map((ml) => [ml, page(code, ml)])))}`);
    const title = `${theme.label} · ${S.title} | DS Service`;
    const desc = `${cat.desc[l]} ${S.cta}`;
    h = h.replace(/<meta name="robots"[^>]*>/, '<meta name="robots" content="noindex, follow">')
      .replace(/<title>[\s\S]*?<\/title>/, `<title>${escA(title)}</title>`)
      .replace(/<meta name="description"[^>]*>/, `<meta name="description" content="${escA(desc)}">`)
      .replace(/<meta property="og:site_name"[^>]*>/, '<meta property="og:site_name" content="DS Service">')
      .replace(/<meta property="og:title"[^>]*>/, `<meta property="og:title" content="${escA(title)}">`)
      .replace(/<meta property="og:description"[^>]*>/, `<meta property="og:description" content="${escA(desc)}">`)
      .replace(/<meta property="og:url"[^>]*>/, `<meta property="og:url" content="${abs(code, l)}">\n<meta property="og:image" content="https://dsfabio.com/og-image.png">`)
      .replace(/<meta property="og:locale"[^>]*>/, `<meta property="og:locale" content="${S.locale}">`)
      .replace(/<meta name="twitter:card"[^>]*>/, '<meta name="twitter:card" content="summary_large_image">')
      .replace(/<link rel="canonical"[^>]*>\n/, '')
      .replace(/<link rel="alternate" hreflang[^>]*>\n?/g, '')
      .replace('<link rel="icon"', () => `<link rel="canonical" href="${abs(code, l)}">\n${SITE_LANGS.map((x) => `<link rel="alternate" hreflang="${x}" href="${abs(code, x)}">`).join('\n')}\n<link rel="alternate" hreflang="x-default" href="${abs(code, 'it')}">\n<link rel="icon"`)
      .replace(/<html lang="(\w+)"/, `<html lang="$1" data-site-lang="${l}"`)
      .replace('<a class="skip"', `<div class="demo">${escA(S.band)}</div>\n<a class="skip"`)
      .replace('</style>', '.demo{background:var(--ink);color:var(--bg);text-align:center;font:500 .7rem/1.4 var(--f-ui);letter-spacing:.06em;padding:8px 12px}\n</style>')
      .replace('</body>', `<script src="/assets/trial.js" data-model="${escA(theme.label)}" defer></script>\n</body>`);
    write(l === 'it' ? path.join(fab, `${code}.html`) : path.join(fab, l, `${code}.html`), h);
  }
}
// loghi d'esempio dei locali di fantasia (modelli illustrati)
fs.mkdirSync(path.join(fab, 'assets/loghi'), { recursive: true });
for (const f of fs.readdirSync(path.join(root, 'assets/loghi'))) {
  const dst = path.join(fab, 'assets/loghi', f);
  if (!fs.existsSync(dst) || !fs.readFileSync(dst).equals(fs.readFileSync(path.join(root, 'assets/loghi', f)))) { fs.copyFileSync(path.join(root, 'assets/loghi', f), dst); console.log('logo', f); }
}
// caratteri: tutti quelli dei modelli (v2-* e quelli dei rifacimenti), con le licenze
for (const f of fs.readdirSync(path.join(root, 'assets/fonts')).filter((x) => /\.(woff2|txt)$/.test(x))) {
  const dst = path.join(fab, 'assets/fonts', f);
  if (!fs.existsSync(dst) || !fs.readFileSync(dst).equals(fs.readFileSync(path.join(root, 'assets/fonts', f)))) fs.copyFileSync(path.join(root, 'assets/fonts', f), dst);
}

// ---------------------------------------------------------------- regione tra due segni
// la prima volta inserisce start+body+end+after dopo "where"; poi sostituisce solo body
function region(s, start, end, body, where, after = '') {
  const a = s.indexOf(start), b = s.indexOf(end);
  if (a >= 0 && b > a) return s.slice(0, a + start.length) + body + s.slice(b);
  if (!where) throw new Error(`segni ${start} non trovati`);
  const i = s.indexOf(where);
  if (i < 0) throw new Error(`punto di inserimento non trovato: ${where.slice(0, 40)}`);
  return s.slice(0, i + where.length) + start + body + end + after + s.slice(i + where.length);
}

// ---------------------------------------------------------------- pagina Modelli
const TOTAL = CODES.length;
const card = (code, k) => {
  const t = V2_THEMES[code], c = CATALOG[code];
  return `
      <article class="card model rv" data-g="${c.group}" style="--d:${k}">
        <div class="m-prev" style="background:${c.bg}"><span class="phone" aria-hidden="true"><span class="ph-ph">${c.emoji}</span><img class="ph-img" src="assets/anteprime/${code}.jpg?v=${THUMB_V}" alt="" width="390" height="808" decoding="async"><iframe data-src="${code}" title="Anteprima animata del menu ${escA(t.label)}" tabindex="-1" scrolling="no"></iframe></span><a class="m-hit" href="${code}" aria-label="Apri l'anteprima del modello ${escA(t.label)}"></a>${Number(code.slice(4)) > 100 ? '<span class="m-code">🆕 Nuovo</span>' : ''}</div>
        <div class="m-body">
          <span class="m-group">${GROUP_LABEL[c.group]}</span>
          <h2>${escA(t.label)}</h2>
          <p>${escA(c.desc.it)}</p>
          <div class="tagline">${c.tags.it.map((x) => `<span>${escA(x)}</span>`).join('')}</div>
          <div class="m-actions">
            <a class="btn btn-ghost sm" href="${code}">👀 Anteprima</a>
            <a class="btn btn-main sm" href="attiva" data-open data-model="${escA(t.label)}">Lo voglio</a>
          </div>
        </div>
      </article>`;
};
{
  const f = path.join(fab, 'modelli.html');
  let s = read(f);
  // le schede scritte a mano dei modelli storici: tolte, ora sono tutte generate qui
  s = s.replace(/\n      <article class="card model rv"[^>]*>\n        <div class="m-prev"[\s\S]*?<\/article>(?=\n)/g, (m, off) => {
    const a = s.indexOf('<!-- modelli v2: inizio -->'), b = s.indexOf('<!-- modelli v2: fine -->');
    return a >= 0 && off > a && off < b ? m : '';
  });
  s = region(s, '<!-- modelli v2: inizio -->', '<!-- modelli v2: fine -->', `${CODES.map(card).join('')}\n      `, '    <div class="grid-m" id="grid">\n      ', '\n      ');
  s = s.replace(/<strong>\d+ modelli pronti<\/strong>/, `<strong>${TOTAL} modelli pronti</strong>`);
  // elenco per Google: prima i modelli v2, poi gli altri
  s = s.replace(/("mainEntity": \{"@type": "ItemList", "itemListElement": )(\[[\s\S]*?\])(\}\}<\/script>)/, (m, a, list, c) => {
    const all = CODES.map((code) => ({ '@type': 'ListItem', position: 0, name: V2_THEMES[code].label, url: `https://dsfabio.com/${code}` }));
    all.forEach((x, i) => { x.position = i + 1; });
    return a + JSON.stringify(all).replace(/,"/g, ', "').replace(/":/g, '": ').replace(/\},\{/g, '}, {') + c;
  });
  write(f, s);
}
const WORD = {
  it: (n) => ({ 20: 'Venti', 21: 'Ventuno', 22: 'Ventidue', 23: 'Ventitré', 24: 'Ventiquattro', 25: 'Venticinque', 26: 'Ventisei', 27: 'Ventisette', 28: 'Ventotto', 29: 'Ventinove', 30: 'Trenta', 31: 'Trentuno', 32: 'Trentadue', 33: 'Trentatré' })[n],
  en: (n) => ({ 20: 'Twenty', 21: 'Twenty-one', 22: 'Twenty-two', 23: 'Twenty-three', 24: 'Twenty-four', 25: 'Twenty-five', 26: 'Twenty-six', 27: 'Twenty-seven', 28: 'Twenty-eight', 29: 'Twenty-nine', 30: 'Thirty', 31: 'Thirty-one', 32: 'Thirty-two', 33: 'Thirty-three' })[n],
  es: (n) => ({ 20: 'Veinte', 21: 'Veintiún', 22: 'Veintidós', 23: 'Veintitrés', 24: 'Veinticuatro', 25: 'Veinticinco', 26: 'Veintiséis', 27: 'Veintisiete', 28: 'Veintiocho', 29: 'Veintinueve', 30: 'Treinta', 31: 'Treinta y un', 32: 'Treinta y dos', 33: 'Treinta y tres' })[n],
  pt: (n) => ({ 20: 'Vinte', 21: 'Vinte e um', 22: 'Vinte e dois', 23: 'Vinte e três', 24: 'Vinte e quatro', 25: 'Vinte e cinco', 26: 'Vinte e seis', 27: 'Vinte e sete', 28: 'Vinte e oito', 29: 'Vinte e nove', 30: 'Trinta', 31: 'Trinta e um', 32: 'Trinta e dois', 33: 'Trinta e três' })[n],
  de: (n) => ({ 20: 'Zwanzig', 21: 'Einundzwanzig', 22: 'Zweiundzwanzig', 23: 'Dreiundzwanzig', 24: 'Vierundzwanzig', 25: 'Fünfundzwanzig', 26: 'Sechsundzwanzig', 27: 'Siebenundzwanzig', 28: 'Achtundzwanzig', 29: 'Neunundzwanzig', 30: 'Dreißig', 31: 'Einunddreißig', 32: 'Zweiunddreißig', 33: 'Dreiunddreißig' })[n],
  fr: (n) => ({ 20: 'Vingt', 21: 'Vingt et un', 22: 'Vingt-deux', 23: 'Vingt-trois', 24: 'Vingt-quatre', 25: 'Vingt-cinq', 26: 'Vingt-six', 27: 'Vingt-sept', 28: 'Vingt-huit', 29: 'Vingt-neuf', 30: 'Trente', 31: 'Trente et un', 32: 'Trente-deux', 33: 'Trente-trois' })[n],
};
const IT_WORDS = 'Ventuno|Ventidue|Ventitré|Ventiquattro|Venticinque|Ventisei|Ventisette|Ventotto|Ventinove|Trenta|Trentuno|Trentadue|Trentatré|Venti';
{
  const f = path.join(fab, 'index.html');
  let s = read(f);
  s = s.replace(/Vedi tutti i \d+ modelli/, `Vedi tutti i ${TOTAL} modelli`).replace(new RegExp(`(${IT_WORDS}) stili diversi`), `${WORD.it(TOTAL)} stili diversi`);
  write(f, s);
}

// ---------------------------------------------------------------- modelli tolti: pagine e miniature via
for (const dir of ['', ...SITE_LANGS.filter((l) => l !== 'it').map((l) => `${l}/`)]) {
  for (const f of fs.existsSync(path.join(fab, dir)) ? fs.readdirSync(path.join(fab, dir)) : []) {
    const m = f.match(/^(mdc-\d{3})\.html$/);
    if (m && !CODES.includes(m[1])) { fs.rmSync(path.join(fab, dir, f)); console.log('tolto', `dsfabio/${dir}${f}`); }
  }
}
for (const dir of [path.join(fab, 'assets/anteprime'), path.join(gest, 'assets/anteprime')]) {
  for (const f of fs.existsSync(dir) ? fs.readdirSync(dir) : []) {
    const m = f.match(/^(mdc-\d{3})\.jpg$/);
    if (m && !CODES.includes(m[1])) { fs.rmSync(path.join(dir, f)); console.log('tolta', path.relative(path.dirname(fab), path.join(dir, f))); }
  }
}

// modelli mostrati in ogni pagina «menu digitale per …», nell'ordine
const SECTOR = {
  ristorante: ['mdc-114', 'mdc-115', 'mdc-101', 'mdc-001', 'mdc-017', 'mdc-005'],
  pizzeria: ['mdc-102', 'mdc-101', 'mdc-003'],
  bar: ['mdc-112', 'mdc-113', 'mdc-004', 'mdc-103', 'mdc-106', 'mdc-020', 'mdc-007'],
  hamburgeria: ['mdc-105', 'mdc-010', 'mdc-011', 'mdc-113'],
  'kebab-piadineria': ['mdc-109', 'mdc-110', 'mdc-107', 'mdc-108', 'mdc-013', 'mdc-012'],
  sushi: ['mdc-111', 'mdc-015', 'mdc-104', 'mdc-009', 'mdc-115', 'mdc-006'],
};
const sectorCard = (code) => {
  const t = V2_THEMES[code], c = CATALOG[code];
  return `
      <article class="card model rv" data-g="${c.group}">
        <div class="m-prev" style="background:${c.bg}"><span class="phone" aria-hidden="true"><span class="ph-ph">${c.emoji}</span><img class="ph-img" loading="lazy" src="assets/anteprime/${code}.jpg?v=${THUMB_V}" alt="" width="390" height="808" decoding="async"></span><a class="m-hit" href="${code}" aria-label="Apri l'anteprima del modello ${escA(t.label)}"></a></div>
        <div class="m-body">
          <span class="m-group">${GROUP_LABEL[c.group]}</span>
          <h2>${escA(t.label)}</h2>
          <p>${escA(c.desc.it)}</p>
          <div class="tagline">${c.tags.it.map((x) => `<span>${escA(x)}</span>`).join('')}</div>
          <div class="m-actions">
            <a class="btn btn-ghost sm" href="${code}">👀 Anteprima</a>
            <a class="btn btn-main sm" href="attiva" data-open data-model="${escA(t.label)}">Lo voglio</a>
          </div>
        </div>
      </article>`;
};

// ---------------------------------------------------------------- schede dei modelli nelle altre pagine
// pagine per tipo di locale (menu-digitale-*.html) e home: le schede scritte a mano restano dove sono,
// ma testo, etichette, colore e miniatura vengono dal catalogo, così corrispondono ai menu veri
{
  const pages = fs.readdirSync(fab).filter((f) => /^menu-digitale-.+\.html$/.test(f) || f === 'index.html');
  for (const f of pages) {
    const file = path.join(fab, f);
    let s = read(file);
    const fix = (card, code) => {
      const t = V2_THEMES[code], c = CATALOG[code];
      if (!t || !c) return card;
      const tags = c.tags.it.map((x) => `<span>${escA(x)}</span>`).join('');
      return card
        .replace(/(<div class="m-prev" style="background:)[^"]*"/, `$1${c.bg}"`)
        .replace(/<span class="ph-ph">[^<]*<\/span>/, `<span class="ph-ph">${c.emoji}</span>`)
        .replace(/(<(h2|h3)>)[^<]*(<\/\2>)\s*<p>[\s\S]*?<\/p>/, (m, a, tag, b) => `${a}${escA(t.label)}${b}<p>${escA(c.desc.it)}</p>`)
        .replace(/<div class="tagline">[\s\S]*?<\/div>/, `<div class="tagline">${tags}</div>`)
        .replace(/(aria-label="Apri l'anteprima del modello )[^"]*"/, `$1${escA(t.label)}"`)
        .replace(/(data-model=")[^"]*"/, `$1${escA(t.label)}"`)
        .replace(/(assets\/anteprime\/mdc-\d{3}\.jpg)(\?v=\w+)?/, `$1?v=${THUMB_V}`);
    };
    // pagine per tipo di locale: l'elenco dei modelli si riscrive da SECTOR (i modelli tolti spariscono)
    const key = (f.match(/^menu-digitale-(.+)\.html$/) || [])[1];
    if (key && SECTOR[key]) {
      const grid = SECTOR[key].map((code) => sectorCard(code)).join('');
      s = s.replace(/(<div class="grid-m">)[\s\S]*?(\n    <\/div>\n  <\/div>\n<\/section>)/, (m, a, b) => `${a}${grid}${b}`);
    }
    s = s.replace(/<article class="card model[^>]*>[\s\S]*?<\/article>/g, (card) => { const m = card.match(/href="(mdc-\d{3})"/); return m ? fix(card, m[1]) : card; });
    s = s.replace(/<a class="card demo[^>]*href="(mdc-\d{3})"[^>]*>[\s\S]*?<\/a>\n/g, (card, code) => fix(card, code));
    write(file, s);
  }
}

// miniature nel gestionale: stessa versione della cache
{
  const f = path.join(gest, 'assets/js/menu.js');
  if (fs.existsSync(f)) write(f, read(f).replace(/(themeThumbUrl = \(id\) => `\/assets\/anteprime\/\$\{themePreviewPage\(id\)\}\.jpg\?v=)\w+/, `$1${THUMB_V}`));
}
// illustrazioni dei piatti nel gestionale (editor del menu): stessa copia del motore
write(path.join(gest, 'assets/js/icons-food.js'), `// Copia di dsmenu/engine/icons-food.js (la scrive dsmenu/tools/v2-sync.mjs): modificare lì, non qui.\n${read(path.join(root, 'engine/icons-food.js'))}`);
// regole per scegliere l'illustrazione dal nome del piatto: le usano il gestionale e, inserite dalle build,
// Lia, Robert e menu-ai (dopo l'AI vincono le regole: un vino è sempre un calice, un caffè sempre una tazzina)
write(path.join(gest, 'assets/js/icon-rules.js'), `// Copia di dsmenu/engine/icon-rules.js (la scrive dsmenu/tools/v2-sync.mjs): modificare lì, non qui.\n${read(path.join(root, 'engine/icon-rules.js'))}`);
// elenco delle illustrazioni per Lia, Robert e menu-ai: scelgono il disegno di ogni piatto (chiave → nome)
{
  const { FOOD_ICON_LABELS } = await import(pathToFileURL(path.join(root, 'engine/icons-food.js')).href);
  const list = `const FOOD_ICONS = ${JSON.stringify(FOOD_ICON_LABELS)};`;
  const re = /(\/\/ illustrazioni: inizio[^\n]*\n)[\s\S]*?(\/\/ illustrazioni: fine)/;
  for (const [rel, exp] of [['tools/lia/rules.mjs', 'export '], ['tools/robert/main.js', ''], ['supabase/functions/menu-ai/index.ts', '']]) {
    const f = path.join(gest, rel);
    if (!fs.existsSync(f)) continue;
    const src = read(f);
    if (!re.test(src)) { console.log('ATTENZIONE: segnaposto delle illustrazioni mancante in', rel); continue; }
    write(f, src.replace(re, (m, a, b) => `${a}${exp}${list}\n${b}`));
  }
}
// llms.txt di dsfabio.com (per gli assistenti AI): un esempio per ogni modello
{
  const f = path.join(fab, 'llms.txt');
  if (fs.existsSync(f)) {
    const lines = CODES.map((c) => `- [Esempio ${V2_THEMES[c].label}](https://dsfabio.com/${c}): ${CATALOG[c].desc.it.split(/(?<=\.) /)[0].replace(/\.$/, '')}.`).join('\n');
    write(f, read(f).replace(/(<!-- modelli: inizio[^>]*-->\n)[\s\S]*?(<!-- modelli: fine -->)/, (m, a, b) => `${a}${lines}\n${b}`));
  }
}
// ---------------------------------------------------------------- home di dsmenu.it (questa cartella): modelli, telefono e tablet
// le anteprime della home puntano alle pagine dimostrative e alle miniature di dsfabio.com: stesso elenco dei modelli
const HOME_FEAT = ['mdc-102', 'mdc-114', 'mdc-111', 'mdc-105', 'mdc-112'];   // i primi cinque: pulsanti del telefono in alto
const HOME_TABLET = 'mdc-114', HOME_PHONE = 'mdc-110';
const HOME_F = { ristorante: 'ristorante', bistrot: 'ristorante', pizzeria: 'pizzeria', sushi: 'pesce', burger: 'burger', bar: 'bar', street: 'street' };
const homeOrder = [...HOME_FEAT, ...CODES.filter((c) => !HOME_FEAT.includes(c)).sort((a, b) => (b > 'mdc-100') - (a > 'mdc-100') || (a < b ? -1 : 1))];
for (const l of SITE_LANGS) {
  const f = path.join(root, l === 'it' ? 'index.html' : `${l}/index.html`);
  if (!fs.existsSync(f)) continue;
  let s = read(f);
  const thumb = (c) => `https://dsfabio.com/assets/anteprime/${c}.jpg?v=${THUMB_V}`;
  const demo = (c) => `https://dsfabio.com/${l === 'it' ? '' : `${l}/`}${c}`;
  const list = homeOrder.map((c) => `  {s:'${c}', n:'${escJ(V2_THEMES[c].label)}', f:'${HOME_F[CATALOG[c].group] || 'ristorante'}', tg:'${escJ(CATALOG[c].tags[l].slice(0, 2).join(' · '))}'}`).join(',\n');
  s = s.replace(/var T = \[\n[\s\S]*?\n\];/, () => `var T = [\n${list}\n];`)
    .replace(/var V = '\?v=\w+';/, `var V = '?v=${THUMB_V}';`)
    .replace(/(<link rel="preload" as="image" href=")[^"]*(")/, (m, a, b) => a + thumb(HOME_FEAT[0]) + b)
    .replace(/(id="live-img" src=")[^"]*(" alt=")[^"]*(")/, (m, a, b, c) => {
      const pre = (s.match(/\$\('#live-img'\)\.alt = '([^']*)' \+ t\.n/) || [, ''])[1];
      return a + thumb(HOME_FEAT[0]) + b + escA(pre + V2_THEMES[HOME_FEAT[0]].label) + c;
    })
    .replace(/(id="live-tap" href=")[^"]*(")/, (m, a, b) => a + demo(HOME_FEAT[0]) + b)
    .replace(/(id="live-open" href=")[^"]*(")/, (m, a, b) => a + demo(HOME_FEAT[0]) + b)
    .replace(/(<div class="tablet"><div class="screen" data-src=")[^"]*(" data-w="820"[^>]*><img class="shot" src=")[^"]*(")/, (m, a, b, c) => a + HOME_TABLET + b + thumb(HOME_TABLET) + c)
    .replace(/(<div class="phone"><div class="screen" data-src=")[^"]*(" data-w="390"[^>]*><div class="notch"><\/div><img class="shot" src=")[^"]*(")/, (m, a, b, c) => a + HOME_PHONE + b + thumb(HOME_PHONE) + c);
  let k = 0;
  s = s.replace(/(<span class="dev-tag" style="[^"]*">)[^<]*(<\/span>)/g, (m, a, b) => { const c = [HOME_TABLET, HOME_PHONE][k++]; return c ? `${a}${CATALOG[c].emoji} ${escA(V2_THEMES[c].label)}${b}` : m; });
  write(f, s);
}

// ---------------------------------------------------------------- pagina Attiva (sito e copia nel gestionale)
const themeLines = CODES.map((code) => `\n                ['${code}', '${escJ(V2_THEMES[code].label)}', '${escJ(CATALOG[code].short.it)}', '${code}'],`).join('') + '\n                ';
for (const f of [path.join(fab, 'attiva.html'), path.join(gest, 'modulo-sito/attiva.html')]) {
  if (!fs.existsSync(f)) continue;
  let s = read(f);
  // voci scritte a mano (modelli storici, con le vecchie pagine): tolte, ora sono tutte generate
  s = s.replace(/\n                \['mdc-\d{3}', '[^\n]*\],?(?=\n)/g, (m, off) => {
    const a = s.indexOf('// modelli v2: inizio'), b = s.indexOf('// modelli v2: fine');
    return a >= 0 && off > a && off < b ? m : '';
  });
  s = region(s, '// modelli v2: inizio', '// modelli v2: fine', themeLines, '              var THEMES = [\n                ', '\n                ');
  write(f, s);
}

// ---------------------------------------------------------------- traduzioni del sito
for (const l of SITE_LANGS.filter((x) => x !== 'it')) {
  const f = path.join(fab, 'tools/i18n', `${l}.json`);
  const d = JSON.parse(read(f));
  const out = {};
  for (const [k, v] of Object.entries(d)) {
    let nk = k, nv = v;
    const m1 = k.match(/^<1>Vedi tutti i (\d+) modelli →<\/1>$/), m2 = k.match(/^<1>(\d+) modelli pronti<\/1>/);
    if ((m1 || m2) && +(m1 || m2)[1] >= 20) { const old = (m1 || m2)[1]; nk = k.replace(old, String(TOTAL)); nv = v.replace(old, String(TOTAL)); }
    const m3 = k.match(new RegExp(`^(${IT_WORDS}) stili diversi`));
    if (m3) {
      nk = k.replace(m3[1], WORD.it(TOTAL));
      // la parola tradotta all'inizio della frase (21 era il numero di partenza)
      const words = [{ en: 'Twenty-one', es: 'Veintiún', pt: 'Vinte e um', de: 'Einundzwanzig', fr: 'Vingt et un' }[l], ...Array.from({ length: 14 }, (_, i) => WORD[l](20 + i))];
      const old = words.filter((w) => w && v.startsWith(w)).sort((a, b) => b.length - a.length)[0];
      if (old) nv = WORD[l](TOTAL) + v.slice(old.length);
    }
    out[nk] = nv;
  }
  // nelle pagine «&» è scritto &amp;: le chiavi devono essere uguali al testo della pagina
  const amp = (x) => String(x).replace(/&(?!amp;)/g, '&amp;');
  // testo della pagina: &amp;; attributi (aria-label, title): & così com'è → servono tutte e due le chiavi
  const put = (k, v) => { out[amp(k)] = amp(v); out[String(k).replace(/&amp;/g, '&')] = String(v).replace(/&amp;/g, '&'); };
  for (const code of CODES) {
    const t = V2_THEMES[code], c = CATALOG[code];
    put(t.label, t.label);
    put(`Anteprima animata del menu ${t.label}`, { en: `Animated preview of the ${t.label} menu`, es: `Vista previa animada del menú ${t.label}`, pt: `Pré-visualização animada do menu ${t.label}`, de: `Animierte Vorschau der Speisekarte ${t.label}`, fr: `Aperçu animé du menu ${t.label}` }[l]);
    put(`Apri l'anteprima del modello ${t.label}`, { en: `Open the preview of the ${t.label} template`, es: `Abrir la vista previa de la plantilla ${t.label}`, pt: `Abrir a pré-visualização do modelo ${t.label}`, de: `Vorschau der Vorlage ${t.label} öffnen`, fr: `Ouvrir l'aperçu du modèle ${t.label}` }[l]);
    put(c.desc.it, c.desc[l]);
    put(c.tags.it.map((x, i) => `<${i + 1}>${x}</${i + 1}>`).join(''), c.tags[l].map((x, i) => `<${i + 1}>${x}</${i + 1}>`).join(''));
    put(c.short.it, c.short[l]);
  }
  write(f, `${JSON.stringify(out, null, 1)}\n`.replace(/\n$/, read(f).endsWith('\n') ? '\n' : ''));
}

// ---------------------------------------------------------------- gestionale
if (fs.existsSync(path.join(gest, 'assets/js/menu.js'))) {
  const f = path.join(gest, 'assets/js/menu.js');
  let s = read(f);
  // voci scritte a mano dei modelli storici (e i loro commenti): tolte, ora sono tutte generate
  s = s.replace(/\n  (\/\/ temi animati[^\n]*|\{ id: 'mdc-0\d\d'[^\n]*\},)(?=\n)/g, '');
  const lines = CODES.map((code) => `\n  { id: '${code}', name: '${escJ(V2_THEMES[code].label)} – ${escJ(CATALOG[code].short.it)}' },`).join('');
  s = region(s, '  // modelli v2: inizio (dsmenu/engine, menu in it/fr/en/es; generato da dsmenu/tools/v2-sync.mjs)', '\n  // modelli v2: fine', lines, 'export const THEMES = [\n', '\n');
  write(f, s);
  const q = path.join(gest, 'assets/js/menu-qr.js');
  // colori scritti a mano dei modelli storici: tolti, ora sono tutti generati
  let qs = read(q).replace(/\n  'mdc-0\d\d': \['#[0-9a-f]{6}', '#[0-9a-f]{6}'\],(?: 'mdc-0\d\d': \['#[0-9a-f]{6}', '#[0-9a-f]{6}'\],)*(?=\n)/g, '');
  const pal = CODES.map((code) => `\n  '${code}': ['${CATALOG[code].qr[0]}', '${CATALOG[code].qr[1]}'],`).join('');
  qs = region(qs, '\n  // modelli v2: inizio', '\n  // modelli v2: fine', pal, 'const PALETTE = {');
  write(q, qs);
  for (const code of CODES) {
    const src = path.join(fab, 'assets/anteprime', `${code}.jpg`), dst = path.join(gest, 'assets/anteprime', `${code}.jpg`);
    if (fs.existsSync(src) && (!fs.existsSync(dst) || !fs.readFileSync(dst).equals(fs.readFileSync(src)))) { fs.copyFileSync(src, dst); console.log('miniatura', code); }
  }
}
const missing = CODES.filter((c) => !fs.existsSync(path.join(fab, 'assets/anteprime', `${c}.jpg`)));
if (missing.length) console.log('mancano le miniature (390×808, da /<codice>?anteprima):', missing.join(', '));
console.log(`fatto: ${CODES.length} modelli v2, ${TOTAL} modelli in tutto. Ora in dsfabio: python3 tools/i18n.py build`);

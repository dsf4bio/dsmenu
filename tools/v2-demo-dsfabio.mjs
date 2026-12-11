// =====================================================================
// Pagine dimostrative dei modelli v2 per dsfabio.com (la pagina "Modelli",
// l'anteprima del modulo "Attiva" e le miniature).
//   node tools/v2-demo-dsfabio.mjs ../dsfabio
// Scrive <dsfabio>/<codice>.html e <dsfabio>/<lingua>/<codice>.html per
// le 6 lingue del sito, e copia i caratteri v2 in <dsfabio>/assets/fonts.
// Il menu si vede in it, fr, en, es; sulle pagine de e pt in inglese
// (le scritte del sito intorno, fascia e invito, restano nella lingua della pagina).
// Locale, piatti e prezzi sono di fantasia (tests/fixture-v2-osteria.json,
// qui con tutte le traduzioni).
// Le pagine NON passano da tools/i18n.py di dsfabio (vedi V2_DEMOS lì).
// =====================================================================
import fs from 'node:fs';
import path from 'node:path';
import { renderV2 } from '../engine/render.js';
import { V2_THEMES } from '../engine/themes.js';

const out = path.resolve(process.argv[2] || '../dsfabio');
if (!fs.existsSync(path.join(out, 'attiva.html'))) throw new Error(`${out} non sembra la cartella di dsfabio`);
const root = process.cwd();

// ---------- dati: quelli dei test, con tutte le traduzioni ----------
const demo = JSON.parse(fs.readFileSync(path.join(root, 'tests/fixture-v2-osteria.json'), 'utf8'));
delete demo._nota;
const TR = {
  a1: { es: { name: 'Tabla del Ponte', description: 'Mortadela, jamón de Parma de 24 meses, squacquerone y crescentine fritas' },
    en: { labels: ['For sharing'] }, fr: { labels: ['À partager'] }, esl: ['Para compartir'] },
  a2: { fr: { name: 'Petits piments et ricotta', description: 'Piments doux sautés, ricotta de brebis, huile nouvelle' },
    es: { name: 'Pimientos dulces y ricotta', description: 'Pimientos dulces salteados, ricotta de oveja, aceite nuevo' } },
  a3: { en: { name: 'Marinated anchovies', description: 'Citrus, wild fennel and toasted bread' },
    fr: { name: 'Anchois marinés', description: 'Agrumes, fenouil sauvage et pain grillé' },
    es: { name: 'Boquerones marinados', description: 'Cítricos, hinojo silvestre y pan tostado' } },
  p2: { fr: { name: 'Tortellini en bouillon de chapon', description: 'Farcis de longe de porc, mortadelle et Parmigiano' },
    es: { name: 'Tortellini en caldo de capón', description: 'Rellenos de lomo, mortadela y Parmigiano' } },
  p3: { en: { name: 'Gramigna with sausage and peas', description: 'Short egg pasta, Mora Romagnola pork sausage' },
    fr: { name: 'Gramigna saucisse et petits pois', description: 'Pâtes courtes aux œufs, saucisse de porc Mora Romagnola' },
    es: { name: 'Gramigna con salchicha y guisantes', description: 'Pasta corta al huevo, salchicha de cerdo Mora Romagnola' } },
  p4: { en: { name: 'Balanzoni with butter and sage', description: 'Green pasta filled with ricotta and mortadella' },
    fr: { name: 'Balanzoni beurre et sauge', description: 'Pâtes vertes farcies à la ricotta et à la mortadelle' },
    es: { name: 'Balanzoni con mantequilla y salvia', description: 'Pasta verde rellena de ricotta y mortadela' } },
  s1: { en: { name: 'Bolognese cutlet', description: 'Parma ham and melted Parmigiano, mashed potatoes' },
    fr: { name: 'Escalope à la bolonaise', description: 'Jambon cru et Parmigiano fondu, purée de pommes de terre' },
    es: { name: 'Escalope a la boloñesa', description: 'Jamón curado y Parmigiano fundido, puré de patatas' } },
  s2: { en: { name: 'Meatballs in tomato sauce', description: 'The way grandma made them, with country bread', labels: ['Most popular'] },
    fr: { name: 'Boulettes à la sauce tomate', description: 'Comme les faisait grand-mère, avec du pain de campagne', labels: ['La plus demandée'] },
    es: { name: 'Albóndigas en salsa de tomate', description: 'Como las hacía la abuela, con pan de pueblo', labels: ['La más pedida'] } },
  s3: { en: { name: 'Aubergine parmigiana', description: 'Baked, with basil and fior di latte' },
    fr: { name: 'Aubergines à la parmesane', description: 'Au four, avec basilic et fior di latte' },
    es: { name: 'Berenjenas a la parmesana', description: 'Al horno, con albahaca y fior di latte' } },
  s4: { en: { name: 'Spicy beef stew', description: 'Chilli, red wine and soft polenta' },
    fr: { name: 'Ragoût de bœuf épicé', description: 'Piment, vin rouge et polenta crémeuse' },
    es: { name: 'Estofado de ternera picante', description: 'Guindilla, vino tinto y polenta cremosa' } },
  d1: { en: { name: 'Zuppa inglese', description: 'Alchermes, custard and chocolate' },
    fr: { name: 'Zuppa inglese', description: 'Alchermes, crème pâtissière et chocolat' },
    es: { name: 'Zuppa inglese', description: 'Alchermes, crema pastelera y chocolate' } },
  d2: { en: { name: 'Rice cake', description: 'With almonds and lemon zest' },
    fr: { name: 'Gâteau de riz', description: 'Aux amandes et zeste de citron' },
    es: { name: 'Pastel de arroz', description: 'Con almendras y piel de limón' } },
  d3: { en: { name: 'Lemon sorbet', description: 'Made here' }, fr: { name: 'Sorbet au citron', description: 'Fait maison' },
    es: { name: 'Sorbete de limón', description: 'Hecho en casa' } },
  v3: { en: { name: 'Mineral water' }, fr: { name: 'Eau minérale' }, es: { name: 'Agua mineral' } },
  v4: { en: { name: 'Espresso' }, fr: { name: 'Café' }, es: { name: 'Café' } },
};
const SEC = {
  primi: { en: { subtitle: 'Pasta is rolled out every morning' }, fr: { subtitle: 'Les pâtes sont abaissées chaque matin' }, es: { subtitle: 'La pasta se estira cada mañana' } },
  vini: { en: { subtitle: '' } },
};
const merge = (o, add) => { o.i18n = o.i18n || {}; for (const [l, v] of Object.entries(add)) if (l.length === 2) o.i18n[l] = { ...(o.i18n[l] || {}), ...v }; };
for (const s of demo.data.sections) {
  if (SEC[s.id]) merge(s, SEC[s.id]);
  for (const it of s.items) {
    if (!TR[it.id]) continue;
    merge(it, TR[it.id]);
    if (TR[it.id].esl) it.i18n.es = { ...(it.i18n.es || {}), labels: TR[it.id].esl };
  }
}
demo.info.i18n.es.hours = 'Mar–Dom 12–15 h · 19–23 h';
const t = demo.data.extras.tasting;
t.i18n.fr = { title: 'Le déjeuner du dimanche', items: ['Planche du Ponte', 'Tortellini en bouillon', 'Tagliatelle au ragù', 'Zuppa inglese'], note: 'Pour toute la table, vins non compris.' };
t.i18n.es = { title: 'La comida del domingo', items: ['Tabla del Ponte', 'Tortellini en caldo', 'Tagliatelle al ragú', 'Zuppa inglese'], note: 'Para toda la mesa, vinos no incluidos.' };
demo.data.extras.i18n.es = { note: 'El pan y la pasta los hacemos cada día. **Pregunta por las sugerencias del día** en la pizarra.' };

// ---------- testi del sito intorno al menu ----------
const SITE = {
  it: { title: 'Modello di menu digitale (esempio)', band: 'MODELLO DIMOSTRATIVO · piatti, prezzi e dati sono di fantasia', locale: 'it_IT',
    desc: { 'mdc-101': 'Osteria e trattoria: il menu composto come una carta stampata, in quattro lingue, con filtri per allergeni e ricerca. Modello di menu digitale con QR code: provalo dal telefono, 30 giorni gratis.' } },
  en: { title: 'Digital menu template (example)', band: 'DEMO TEMPLATE · dishes, prices and details are fictional', locale: 'en_GB',
    desc: { 'mdc-101': 'Osteria and trattoria: a menu set like a printed card, in four languages, with allergen filters and search. QR code digital menu template: try it on your phone, 30 days free.' } },
  es: { title: 'Plantilla de menú digital (ejemplo)', band: 'PLANTILLA DE DEMOSTRACIÓN · platos, precios y datos son ficticios', locale: 'es_ES',
    desc: { 'mdc-101': 'Osteria y trattoria: el menú compuesto como una carta impresa, en cuatro idiomas, con filtros de alérgenos y búsqueda. Plantilla de menú digital con código QR: pruébala en el móvil, 30 días gratis.' } },
  pt: { title: 'Modelo de menu digital (exemplo)', band: 'MODELO DE DEMONSTRAÇÃO · pratos, preços e dados são fictícios', locale: 'pt_PT',
    desc: { 'mdc-101': 'Osteria e trattoria: o menu composto como uma carta impressa, em quatro línguas, com filtros de alergénios e pesquisa. Modelo de menu digital com código QR: experimente no telemóvel, 30 dias grátis.' } },
  de: { title: 'Vorlage für digitale Speisekarte (Beispiel)', band: 'DEMO-VORLAGE · Gerichte, Preise und Daten sind frei erfunden', locale: 'de_DE',
    desc: { 'mdc-101': 'Osteria und Trattoria: die Speisekarte gesetzt wie eine gedruckte Karte, in vier Sprachen, mit Allergenfilter und Suche. Vorlage für digitale Speisekarte mit QR-Code: probier sie am Handy aus, 30 Tage gratis.' } },
  fr: { title: 'Modèle de menu digital (exemple)', band: 'MODÈLE DE DÉMONSTRATION · plats, prix et informations sont fictifs', locale: 'fr_FR',
    desc: { 'mdc-101': 'Osteria et trattoria : le menu composé comme une carte imprimée, en quatre langues, avec filtres d’allergènes et recherche. Modèle de menu digital avec QR code : essayez-le sur votre téléphone, 30 jours gratuits.' } },
};
const MENU_LANG = { it: 'it', fr: 'fr', en: 'en', es: 'es', de: 'en', pt: 'en' };
const page = (code, l) => (l === 'it' ? `/${code}` : `/${l}/${code}`);
const abs = (code, l) => `https://dsfabio.com${page(code, l)}`;
const escA = (v) => String(v).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');

for (const [code, theme] of Object.entries(V2_THEMES)) {
  for (const l of Object.keys(SITE)) {
    const S = SITE[l];
    let h = renderV2({ ...structuredClone(demo), slug: code, theme: code }, { theme: code, lang: MENU_LANG[l], basePath: '/x' });
    // selettore della lingua del menu → le pagine del sito nella stessa lingua
    for (const ml of ['it', 'fr', 'en', 'es']) {
      h = h.split(`href="/x${ml === 'it' ? '' : `?lang=${ml}`}"`).join(`href="${page(code, ml)}"`);
    }
    h = h.replace(/"langUrls":\{[^}]*\}/, `"langUrls":${JSON.stringify(Object.fromEntries(['it', 'fr', 'en', 'es'].map((ml) => [ml, page(code, ml)])))}`);
    // testa: come le altre pagine dimostrative di dsfabio.com (non indicizzate, collegate tra le lingue)
    const title = `${theme.label} · ${S.title} | DS Service`;
    const desc = S.desc[code] || S.desc['mdc-101'];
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
      .replace('<link rel="icon"', () => `<link rel="canonical" href="${abs(code, l)}">\n${Object.keys(SITE).map((x) => `<link rel="alternate" hreflang="${x}" href="${abs(code, x)}">`).join('\n')}\n<link rel="alternate" hreflang="x-default" href="${abs(code, 'it')}">\n<link rel="icon"`)
      // lingua del sito per la fascia e l'invito (assets/trial.js); quella del menu resta in lang
      .replace(/<html lang="(\w+)"/, `<html lang="$1" data-site-lang="${l}"`)
      .replace('<a class="skip"', `<div class="demo">${escA(S.band)}</div>\n<a class="skip"`)
      .replace('</style>', '.demo{background:var(--ink);color:var(--bg);text-align:center;font:500 .7rem/1.4 var(--f-ui);letter-spacing:.06em;padding:8px 12px}\n</style>')
      .replace('</body>', `<script src="/assets/trial.js" data-model="${escA(theme.label)}" defer></script>\n</body>`);
    const file = l === 'it' ? path.join(out, `${code}.html`) : path.join(out, l, `${code}.html`);
    fs.writeFileSync(file, h);
    console.log('scritto', path.relative(out, file));
  }
}
for (const f of fs.readdirSync(path.join(root, 'assets/fonts')).filter((x) => x.startsWith('v2-'))) {
  fs.copyFileSync(path.join(root, 'assets/fonts', f), path.join(out, 'assets/fonts', f));
}
console.log('caratteri v2 copiati in assets/fonts');

// =====================================================================
// Motore dei menu v2: dai dati del gestionale alla pagina completa.
// L'HTML esce già pronto dal server (si legge subito, anche senza
// JavaScript, ed è quello che vede Google); assets/v2/menu.js aggiunge
// ricerca, esigenze alimentari, scheda del piatto e "la mia scelta".
//
// Traduzioni dei piatti (facoltative, dal gestionale):
//   sezione.i18n.<lingua>.{title, subtitle}
//   piatto.i18n.<lingua>.{name, description, labels}
//   info.i18n.<lingua>.{tagline, kicker, hours}
//   extras.i18n.<lingua>.note · extras.tasting.i18n.<lingua>.{title, note, items}
// Se manca la traduzione si vede il testo originale, segnato con la sua lingua.
// =====================================================================
import fs from 'node:fs';
import path from 'node:path';
import { T, UI_LANGS, LANG_NAMES, ALLERGEN_KEYS, ALLERGEN_NAMES, baseLang, fmt, priceFmt } from './i18n.js';
import { ALLERGEN_ICONS, UI_ICONS, SOCIAL_ICONS } from './icons.js';
import { foodIcon, iconFor, menuKind } from './icons-food.js';
import { V2_THEMES } from './themes.js';
import { brandColors } from './color.js';

const SUPABASE_URL = process.env.SUPABASE_URL || 'https://xzhbyxvlrxemujrqatbl.supabase.co';
const SITE = 'https://dsmenu.it';

// ---------- utilità ----------
export const esc = (v) => String(v ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
  .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
const bold = (v) => esc(v).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>');
const json = (v) => JSON.stringify(v).replace(/</g, '\\u003c').replace(/\u2028/g, '\\u2028').replace(/\u2029/g, '\\u2029');
const num = (v, d = 0) => (typeof v === 'number' && Number.isFinite(v) ? v : d);
const digits = (v) => String(v || '').replace(/[^\d+]/g, '');
const clean = (v) => String(v ?? '').replace(/\s+/g, ' ').trim();
const PHOTO_RE = new RegExp(`^${SUPABASE_URL.replace(/[.]/g, '\\.')}/storage/v1/object/public/menu-photos/[0-9a-f-]{36}/[A-Za-z0-9_-]{6,40}\\.(webp|jpg|jpeg|png)$`);
export const photoOk = (u) => typeof u === 'string' && PHOTO_RE.test(u);
const httpsOk = (u) => typeof u === 'string' && /^https:\/\/[^\s"<>]+$/.test(u);
const slugId = (v, i) => String(v ?? i).replace(/[^A-Za-z0-9_-]/g, '') || String(i);
/** testo per la ricerca: minuscolo e senza accenti */
const fold = (v) => clean(v).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
const FLAGS = ['esaurito', 'novita', 'offerta', 'consigliato', 'stagione'];

// ---------- file del motore (letti una volta) ----------
// CSS senza commenti e spazi inutili: va in linea nella pagina (nessuna richiesta in più)
const cssCache = new Map();
function css(name) {
  if (!cssCache.has(name)) {
    const src = `${asset('base.css')}\n${asset(`themes/${V2_THEMES[name].css}`)}`;
    cssCache.set(name, src.replace(/\/\*[\s\S]*?\*\//g, '').replace(/\s*\n\s*/g, '\n').replace(/\n+/g, '\n').trim());
  }
  return cssCache.get(name);
}
const files = new Map();
function asset(rel) {
  if (!files.has(rel)) files.set(rel, fs.readFileSync(path.join(process.cwd(), 'assets', 'v2', rel), 'utf8'));
  return files.get(rel);
}

/**
 * Testo nella lingua richiesta, se tradotto; altrimenti l'originale.
 * Ritorna l'HTML (già pulito) con lang="…" quando la lingua è diversa da quella della pagina.
 */
function pick(obj, field, lang, base, render = esc) {
  const tr = lang !== base ? obj?.i18n?.[lang]?.[field] : null;
  const v = clean(tr) ? tr : obj?.[field];
  if (!clean(v)) return { html: '', text: '', original: false };
  const original = lang !== base && !clean(tr);
  return { html: render(v), text: clean(v), original };
}
const withLang = (p, base, tag = 'span', cls = '') => (p.original
  ? `<${tag} lang="${base}"${cls ? ` class="${cls}"` : ''}>${p.html}</${tag}>`
  : (cls || tag !== 'span' ? `<${tag}${cls ? ` class="${cls}"` : ''}>${p.html}</${tag}>` : p.html));

const hourLabel = (h) => `${String(Math.floor(h)).padStart(2, '0')}:${String(Math.round((h % 1) * 60)).padStart(2, '0')}`;

// ---------- pezzi della pagina ----------
function langSwitch(lang, basePath, base) {
  const links = UI_LANGS.map((l) => {
    const href = l === base ? basePath : `${basePath}?lang=${l}`;
    return `<li><a href="${esc(href)}" hreflang="${l}" lang="${l}" data-lang="${l}"${l === lang ? ' aria-current="true"' : ''}><abbr title="${LANG_NAMES[l]}">${l.toUpperCase()}</abbr></a></li>`;
  }).join('');
  return `<nav class="langs" aria-label="${T[lang].language}">${UI_ICONS.globe}<ul>${links}</ul></nav>`;
}

function masthead(r, ctx) {
  const { lang, base, t } = ctx;
  const info = r.info || {};
  const kicker = pick(info, 'kicker', lang, base);
  const tagline = pick(info, 'tagline', lang, base);
  const hours = pick(info, 'hours', lang, base);
  const meta = [r.city ? esc(r.city) : '', hours.html ? withLang(hours, base) : ''].filter(Boolean);
  const words = clean(r.name).split(' ').filter(Boolean);
  // il nome entra parola per parola (animazione del titolo), ma si legge come una frase sola
  const h1 = words.map((w, i) => `<span class="w" style="--i:${i}">${esc(w)}</span>`).join(' ');
  // logo del locale; nelle pagine dimostrative un logo d'esempio (ctx.demoLogo), che il cliente sostituisce col suo
  const logoSrc = photoOk(info.logo) ? info.logo : ctx.demoLogo || '';
  const logo = logoSrc ? `<img class="mast-logo" src="${esc(logoSrc)}" alt="" width="64" height="64" decoding="async">` : '';
  // niente copertina: la testata è il nome del locale, composto dal modello
  return `<header class="mast">
  <button type="button" class="share-open" data-share-open aria-label="${t.share}" aria-haspopup="dialog" aria-controls="share" hidden>${UI_ICONS.share}</button>
  <div class="mast-top">
    <p class="mast-kicker">${logo}${kicker.html ? withLang(kicker, base) : `<span>${t.menu}</span>`}</p>
    ${langSwitch(lang, ctx.basePath, base)}
  </div>
  <h1 class="mast-name" aria-label="${esc(clean(r.name))}"><span aria-hidden="true">${h1}</span></h1>
  <div class="mast-rule" aria-hidden="true"></div>
  ${tagline.html ? `<p class="mast-tag"${tagline.original ? ` lang="${base}"` : ''}>${tagline.html}</p>` : ''}
  ${meta.length ? `<p class="mast-meta">${meta.join('<span aria-hidden="true"> · </span>')}</p>` : ''}
</header>`;
}

function dish(it, i, sid, ctx) {
  const { lang, base, t, price } = ctx;
  const name = pick(it, 'name', lang, base);
  const desc = pick(it, 'description', lang, base);
  if (!name.text) return { html: '', q: '' };
  const id = `d-${sid}-${slugId(it.id, i)}`;
  const al = (Array.isArray(it.allergens) ? it.allergens : []).filter((a) => ALLERGEN_KEYS.includes(a));
  // "Novità" arriva dalle etichette (flags) o dal vecchio segno new dell'editor
  const flags = [...new Set([...(Array.isArray(it.flags) ? it.flags : []), ...(it.new ? ['novita'] : [])])].filter((f) => FLAGS.includes(f)).slice(0, 3);
  const trLabels = lang !== base ? it.i18n?.[lang]?.labels : null;
  const labelsTr = Array.isArray(trLabels) && trLabels.some((x) => clean(x));
  const labels = (labelsTr ? trLabels : Array.isArray(it.labels) ? it.labels : []).map(clean).filter(Boolean).slice(0, 2);
  const labelLang = labelsTr || lang === base ? '' : ` lang="${base}"`;
  const p = num(it.price, 0);
  const veg = it.diet === 'veg' || it.diet === 'vegan';
  const so = flags.includes('esaurito');
  // illustrazione del piatto (solo nei modelli che le usano): scelta nell'editor o indovinata dal nome
  const ic = ctx.theme.icons ? foodIcon(iconFor(it, ctx.secTitle, ctx.theme.iconFallback || 'cloche', ctx.menuKind)) : '';
  const tags = [
    ...flags.map((f) => `<span class="flag f-${f}">${t[f]}</span>`),
    it.diet === 'vegan' ? `<span class="tag tag-veg">${UI_ICONS.leaf}${t.vegan}</span>` : veg ? `<span class="tag tag-veg">${UI_ICONS.leaf}${t.vegetarian}</span>` : '',
    it.spicy ? `<span class="tag tag-hot">${UI_ICONS.chili}${t.spicy}</span>` : '',
    ...labels.map((l) => `<span class="tag tag-lb"${labelLang}>${esc(l)}</span>`),
  ].filter(Boolean).join('');
  const alNames = al.map((a) => ALLERGEN_NAMES[lang][a]);
  const alList = al.length
    ? `<ul class="al" aria-label="${t.allergens}: ${esc(alNames.join(', '))}">${al.map((a) => `<li title="${ALLERGEN_NAMES[lang][a]}">${ctx.theme.allergens === 'text' ? '' : ALLERGEN_ICONS[a]}<span class="al-t">${ALLERGEN_NAMES[lang][a]}</span></li>`).join('')}</ul>` : '';
  // piatto solo testo: nome, descrizione, prezzo, allergeni (e le piccole etichette di testo)
  const q = fold([name.text, desc.text, it.name, it.description, ...labels, ...alNames].join(' '));
  const html = `<li class="dish${so ? ' is-so' : ''}" id="${id}" data-al="${al.join(' ')}"${it.diet === 'vegan' ? ' data-diet="vegan"' : veg ? ' data-diet="veg"' : ''}${it.spicy ? ' data-hot' : ''} data-p="${p}" data-q="${esc(q)}">
  <article class="dish-in" aria-labelledby="${id}-n">${ic ? `
    <span class="dish-ic" aria-hidden="true">${ic}</span>` : ''}
    <div class="dish-head">
      <h3 class="dish-n" id="${id}-n"><button type="button" class="dish-open" aria-haspopup="dialog"${name.original ? ` lang="${base}"` : ''}>${name.html}</button></h3>
      <span class="dish-lead" aria-hidden="true"></span>
      ${p > 0 ? `<p class="dish-p"><data value="${p}">${price(p)}</data></p>` : ''}
    </div>
    ${desc.html ? `<p class="dish-d"${desc.original ? ` lang="${base}"` : ''}>${desc.html}</p>` : ''}
    ${tags || alList ? `<div class="dish-meta">${tags}${alList}</div>` : ''}
    ${so ? '' : `<button type="button" class="dish-add" aria-pressed="false" aria-label="${esc(t.add)}: ${esc(name.text)}">${UI_ICONS.heart}${UI_ICONS.heartFill}</button>`}
  </article>
</li>`;
  return { html, q };
}

function tasting(r, ctx) {
  const { lang, base, t, price } = ctx;
  const x = r.data?.extras?.tasting;
  if (!x || !x.after) return null;
  const title = pick(x, 'title', lang, base);
  const note = pick(x, 'note', lang, base);
  const trItems = lang !== base ? x.i18n?.[lang]?.items : null;
  const items = (Array.isArray(trItems) && trItems.length ? trItems : x.items || []).map(clean).filter(Boolean);
  const itemsOrig = !(Array.isArray(trItems) && trItems.length) && lang !== base;
  const p = num(x.price, 0);
  return {
    after: String(x.after),
    html: `<aside class="tasting" aria-labelledby="tasting-t">
  <p class="tasting-k">${t.tasting}</p>
  <h2 id="tasting-t"${title.original ? ` lang="${base}"` : ''}>${title.html || t.tasting}</h2>
  ${items.length ? `<ol${itemsOrig ? ` lang="${base}"` : ''}>${items.map((s) => `<li>${esc(s)}</li>`).join('')}</ol>` : ''}
  ${p > 0 ? `<p class="tasting-p"><data value="${p}">${price(p)}</data> <span>${t.perPerson}</span></p>` : ''}
  ${note.html ? `<p class="tasting-n"${note.original ? ` lang="${base}"` : ''}>${note.html}</p>` : ''}
</aside>`,
  };
}

function sections(r, ctx) {
  const { lang, base, t, theme } = ctx;
  const list = Array.isArray(r.data?.sections) ? r.data.sections : [];
  const tast = tasting(r, ctx);
  if (theme.icons) ctx.menuKind = menuKind(list);
  const idx = [];
  const out = [];
  list.forEach((s, si) => {
    const sid = `s-${slugId(s.id, si)}`;
    const title = pick(s, 'title', lang, base);
    const sub = pick(s, 'subtitle', lang, base);
    ctx.secTitle = s.title || '';
    const items = (Array.isArray(s.items) ? s.items : []).map((it, i) => dish(it, i, sid, ctx)).filter((d) => d.html);
    if (!title.text && !items.length) return;
    const n = String(idx.length + 1).padStart(2, '0');
    const from = num(s.from, 0);
    const to = num(s.to, 24);
    const timed = !(from <= 0 && to >= 24) && to > from;
    idx.push(`<li><a href="#${sid}"${title.original ? ` lang="${base}"` : ''}>${theme.index === 'num' ? `<span class="n" aria-hidden="true">${n}</span>` : ''}${title.html || n}</a></li>`);
    out.push(`<section class="sec" id="${sid}" aria-labelledby="${sid}-t"${timed ? ` data-from="${from}" data-to="${to}"` : ''}>
  <header class="sec-h">
    ${theme.index === 'num' ? `<p class="sec-no" aria-hidden="true">${n}</p>` : ''}
    <h2 id="${sid}-t"${title.original ? ` lang="${base}"` : ''}>${title.html || n}</h2>
    ${sub.html ? `<p class="sec-sub"${sub.original ? ` lang="${base}"` : ''}>${sub.html}</p>` : ''}
    <p class="sec-meta"><span>${fmt(items.length === 1 ? t.items1 : t.itemsN, { n: items.length })}</span>${timed ? `<span class="sec-hours">${UI_ICONS.clock}<time>${hourLabel(from)}</time>–<time>${hourLabel(to)}</time></span><span class="sec-now" hidden>${t.now}</span>` : ''}</p>
  </header>
  <ul class="dishes" role="list">
${items.map((d) => d.html).join('\n')}
  </ul>
</section>`);
    if (tast && (String(s.id) === tast.after || sid === `s-${tast.after}`)) out.push(tast.html);
  });
  return { index: idx.join(''), body: out.join('\n') };
}

function toolbar(ctx, index) {
  const { t } = ctx;
  return `<div class="bar" data-bar>
  <nav class="idx" aria-label="${t.sections}"><ol>${index}</ol></nav>
  <div class="bar-tools">
    <button type="button" class="tool" data-search-toggle aria-expanded="false" aria-controls="q-box">${UI_ICONS.search}<span class="tool-l">${t.search}</span></button>
    <button type="button" class="tool" data-filters-open aria-haspopup="dialog">${UI_ICONS.filter}<span class="tool-l">${t.filters}</span><span class="tool-badge" data-filter-count hidden></span></button>
  </div>
  <div class="q" id="q-box" hidden>
    <label class="sr" for="q">${t.searchLabel}</label>
    ${UI_ICONS.search}<input id="q" type="search" placeholder="${esc(t.searchPh)}" autocomplete="off" enterkeyhint="search" spellcheck="false">
    <button type="button" class="q-x" data-search-close aria-label="${t.close}">${UI_ICONS.close}</button>
  </div>
</div>
<p class="hidden-note" data-hidden-note hidden><span data-hidden-text></span> <button type="button" data-show-all>${t.showAll}</button></p>`;
}

function filtersDialog(ctx) {
  const { lang, t } = ctx;
  return `<dialog class="sheet" id="filters" aria-labelledby="filters-t">
  <form method="dialog" class="sheet-in">
    <header class="sheet-h"><h2 id="filters-t">${t.filtersTitle}</h2><button type="submit" value="close" class="sheet-x" aria-label="${t.close}">${UI_ICONS.close}</button></header>
    <p class="sheet-hint">${t.filtersHint}</p>
    <fieldset class="f-diet"><legend>${t.diet}</legend>
      <label><input type="checkbox" name="diet" value="veg"><span>${UI_ICONS.leaf}${t.vegetarian}</span></label>
      <label><input type="checkbox" name="diet" value="vegan"><span>${UI_ICONS.leaf}${t.vegan}</span></label>
    </fieldset>
    <fieldset class="f-al"><legend>${t.avoid}…</legend>
      ${ALLERGEN_KEYS.map((a) => `<label><input type="checkbox" name="al" value="${a}"><span data-al-icon="${a}">${ALLERGEN_ICONS[a]}${ALLERGEN_NAMES[lang][a]}</span></label>`).join('\n      ')}
    </fieldset>
    <footer class="sheet-f"><button type="button" class="btn-ghost" data-filters-reset>${t.reset}</button><button type="submit" value="apply" class="btn" data-filters-apply>${t.apply}</button></footer>
  </form>
</dialog>`;
}

function otherDialogs(ctx) {
  const { t } = ctx;
  return `<dialog class="sheet" id="share" aria-labelledby="share-t">
  <div class="sheet-in">
    <header class="sheet-h"><h2 id="share-t">${t.share}</h2><button type="button" class="sheet-x" data-close aria-label="${t.close}">${UI_ICONS.close}</button></header>
    <div class="share-options">
      <a data-share-facebook target="_blank" rel="noopener noreferrer">${SOCIAL_ICONS.facebook}<span>Facebook</span></a>
      <a data-share-whatsapp target="_blank" rel="noopener noreferrer">${SOCIAL_ICONS.whatsapp}<span>WhatsApp</span></a>
      <button type="button" data-share-copy>${UI_ICONS.web}<span>${t.copyLink}</span></button>
    </div>
    <p class="share-status" data-share-status role="status" aria-live="polite"></p>
    <input class="share-link" data-share-link aria-label="${t.copyLink}" type="text" readonly hidden>
  </div>
</dialog>
<dialog class="sheet sheet-dish" id="dish" aria-labelledby="dish-t">
  <div class="sheet-in">
    <header class="sheet-h"><p class="sd-k0" data-dish-sec></p><button type="button" class="sheet-x" data-close aria-label="${t.close}">${UI_ICONS.close}</button></header>
    <div data-dish-body></div>
  </div>
</dialog>
<dialog class="sheet" id="picks" aria-labelledby="picks-t">
  <div class="sheet-in">
    <header class="sheet-h"><h2 id="picks-t">${t.myList}</h2><button type="button" class="sheet-x" data-close aria-label="${t.close}">${UI_ICONS.close}</button></header>
    <p class="picks-empty" data-picks-empty>${t.myListEmpty}</p>
    <ul class="picks" data-picks-list role="list"></ul>
    <p class="picks-total" data-picks-total hidden><span>${t.total}</span><strong></strong></p>
    <p class="sheet-hint">${t.showWaiter}</p>
    <footer class="sheet-f"><button type="button" class="btn-ghost" data-picks-clear>${t.clear}</button><button type="button" class="btn" data-close>${t.close}</button></footer>
  </div>
</dialog>
<button type="button" class="picks-bar" data-picks-open hidden aria-haspopup="dialog">${UI_ICONS.list}<span>${t.myList}</span><span class="picks-bar-n" data-picks-n></span><span class="picks-bar-t" data-picks-sum></span></button>
<aside class="lang-hint" data-lang-hint aria-label="${t.language}" hidden></aside>`;
}

function footer(r, ctx) {
  const { lang, base, t } = ctx;
  const i = r.info || {};
  const hours = pick(i, 'hours', lang, base);
  const wa = digits(i.whatsapp).replace('+', '');
  const maps = httpsOk(i.maps) ? i.maps
    : i.address ? `https://maps.google.com/?q=${encodeURIComponent([i.address, r.city].filter(Boolean).join(', '))}` : '';
  const link = (u) => `href="${esc(u)}" target="_blank" rel="noopener"`;
  const actions = [
    i.phone && `<a class="act" href="tel:${esc(digits(i.phone))}">${UI_ICONS.phone}<span>${t.call}</span></a>`,
    maps && `<a class="act" ${link(maps)}>${UI_ICONS.pin}<span>${t.where}</span></a>`,
    httpsOk(i.reviews) && `<a class="act" ${link(i.reviews)}>${UI_ICONS.star}<span>${t.review}</span></a>`,
    httpsOk(i.website) && `<a class="act" ${link(i.website)}>${UI_ICONS.web}<span>${t.web}</span></a>`,
  ].filter(Boolean).join('');
  // sotto ogni menu: Instagram, Facebook e WhatsApp (poi TikTok, se c'è)
  const social = [
    httpsOk(i.instagram) && `<a ${link(i.instagram)} aria-label="Instagram">${SOCIAL_ICONS.instagram}</a>`,
    httpsOk(i.facebook) && `<a ${link(i.facebook)} aria-label="Facebook">${SOCIAL_ICONS.facebook}</a>`,
    wa && `<a href="https://wa.me/${esc(wa)}" target="_blank" rel="noopener" aria-label="WhatsApp">${SOCIAL_ICONS.whatsapp}</a>`,
    httpsOk(i.tiktok) && `<a ${link(i.tiktok)} aria-label="TikTok">${SOCIAL_ICONS.tiktok}</a>`,
  ].filter(Boolean).join('');
  const rows = [
    i.address && `<div><dt>${t.where}</dt><dd>${esc(i.address)}${r.city && !String(i.address).includes(r.city) ? `, ${esc(r.city)}` : ''}</dd></div>`,
    i.phone && `<div><dt>${t.tel}</dt><dd><a href="tel:${esc(digits(i.phone))}">${esc(i.phone)}</a></dd></div>`,
    hours.html && `<div><dt>${UI_ICONS.clock}</dt><dd${hours.original ? ` lang="${base}"` : ''}>${hours.html}</dd></div>`,
    i.vat && `<div><dt>${t.vat}</dt><dd>${esc(String(i.vat).replace(/^IT/i, '').replace(/\s+/g, ''))}</dd></div>`,
  ].filter(Boolean).join('');
  const ad = `https://dsmenu.it/${lang === 'it' ? '' : lang}?utm_source=dsmenu&amp;utm_medium=menu&amp;utm_campaign=${encodeURIComponent(r.slug || '')}`;
  return `<footer class="foot">
  <div class="foot-in">
    <p class="foot-name">${esc(r.name)}</p>
    ${rows ? `<dl class="foot-info">${rows}</dl>` : ''}
    ${actions ? `<nav class="foot-act" aria-label="${t.contacts}">${actions}</nav>` : ''}
    ${social ? `<nav class="foot-soc" aria-label="${t.follow}">${social}</nav>` : ''}
    <p class="foot-al" role="note">${esc(t.al)}</p>
    <p class="foot-by">${t.by} <a href="${ad}" target="_blank" rel="noopener">DS Service</a> · <a href="${ad}" target="_blank" rel="noopener">${t.want}</a> · <a href="https://dsfabio.com/${lang === 'it' ? '' : `${lang}/`}privacy#menu" target="_blank" rel="noopener">${t.privacy}</a></p>
  </div>
</footer>`;
}

// ---------- pagina completa ----------
/**
 * @param r      risposta di menu_public / menu_preview / lia_preview_public
 * @param opts   { theme, lang (richiesta con ?lang=), preview (non indicizzata), band (fascia ANTEPRIMA), basePath,
 *                demoLogo (solo pagine dimostrative: /assets/loghi/<nome>.svg), shareText e sharePath (solo demo) }
 */
export function renderV2(r, { theme: themeName, lang: wanted, preview = false, band = preview, basePath, demoLogo, shareText, sharePath } = {}) {
  const theme = V2_THEMES[themeName];
  const base = baseLang(r.lang);
  const lang = UI_LANGS.includes(wanted) ? wanted : base;
  const t = shareText ? { ...T[lang], ...shareText } : T[lang];
  const path0 = basePath || `/${r.slug}`;
  const ctx = { lang, base, t, theme, basePath: path0, price: priceFmt(lang), demoLogo: typeof demoLogo === 'string' && /^\/assets\/loghi\/[a-z0-9-]+\.svg$/.test(demoLogo) ? demoLogo : '' };
  const { index, body } = sections(r, ctx);
  const info = r.info || {};
  const brand = brandColors(info.color, theme.bg || '#ffffff', { fill: !!theme.accentFill });
  const noteObj = { note: r.data?.extras?.note, i18n: Object.fromEntries(Object.entries(r.data?.extras?.i18n || {}).map(([k, v]) => [k, { note: v?.note }])) };
  const note = pick(noteObj, 'note', lang, base, bold);

  const url = `${SITE}/${r.slug}`;
  const pageUrl = lang === base ? url : `${url}?lang=${lang}`;
  const tagline = pick(info, 'tagline', lang, base).text;
  const title = `${clean(r.name)} · ${t.menu}${r.city ? ` · ${clean(r.city)}` : ''}`;
  const desc = [tagline, fmt(t.desc, { name: clean(r.name), city: r.city ? `${t.in}${clean(r.city)}` : '' })].filter(Boolean).join(' · ');
  const alternates = preview ? '' : [...UI_LANGS.map((l) => `<link rel="alternate" hreflang="${l}" href="${esc(l === base ? url : `${url}?lang=${l}`)}">`),
    `<link rel="alternate" hreflang="x-default" href="${esc(url)}">`].join('\n');

  // per il telefono: solo le scritte che servono allo script
  const client = {
    slug: r.slug, lang, base,
    ...(sharePath ? { sharePath } : {}),
    t: { hidden1: t.hidden1, hiddenN: t.hiddenN, allergens: t.allergens, noAllergens: t.noAllergens, add: t.add, added: t.added,
      remove: t.remove, noResults: t.noResults, readIn: Object.fromEntries(UI_LANGS.map((l) => [l, T[l].readIn])), close: t.close,
      linkCopied: t.linkCopied, copyFailed: t.copyFailed },
    al: ALLERGEN_NAMES[lang], locale: lang,
    langUrls: Object.fromEntries(UI_LANGS.map((l) => [l, l === base ? path0 : `${path0}?lang=${l}`])),
  };

  return `<!doctype html>
<html lang="${lang}" data-theme="${esc(themeName)}"${theme.accentFill ? ' data-accent="fill"' : ''}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="${preview ? 'noindex, nofollow' : 'index, follow'}">
<title>${esc(title)}</title>
<meta name="description" content="${esc(desc)}">
<meta name="theme-color" content="${theme.colorFromBrand && brand ? brand.accent : theme.color}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="dsmenu.it">
<meta property="og:title" content="${esc(title)}">
<meta property="og:description" content="${esc(desc)}">
<meta property="og:url" content="${esc(pageUrl)}">
<meta property="og:locale" content="${{ it: 'it_IT', fr: 'fr_FR', en: 'en_GB', es: 'es_ES' }[lang]}">
<meta name="twitter:card" content="summary">
${preview ? '' : `<link rel="canonical" href="${esc(pageUrl)}">\n`}${alternates}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
${theme.fonts.map((f) => `<link rel="preload" href="${f}" as="font" type="font/woff2" crossorigin>`).join('\n')}
<style>
${css(themeName)}
</style>
${brand ? `<style>:root{--accent:${brand.accent};--on-accent:${brand.onAccent}}</style>\n` : ''}
</head>
<body>
<a class="skip" href="#menu">${t.skip}</a>
${band ? `<p class="preview-band" role="status">${esc(fmt(t.preview, { n: r.version ?? '' }))}</p>` : ''}
${masthead(r, ctx)}
${toolbar(ctx, index)}
<main id="menu" tabindex="-1">
${note.html ? `<aside class="note" aria-label="${t.note}"><p${note.original ? ` lang="${base}"` : ''}>${note.html}</p></aside>` : ''}
${body}
<p class="empty" data-empty hidden>${t.noResults}</p>
</main>
${footer(r, ctx)}
${filtersDialog(ctx)}
${otherDialogs(ctx)}
<script>window.__DSM=${json(client)};</script>
<script>${asset('fit-title.js')}</script>
<script>${asset('menu.js')}</script>
</body>
</html>
`;
}

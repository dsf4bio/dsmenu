// =====================================================================
// dsmenu.it/<nome-locale>  →  menu del locale, preso dal gestionale.
// Legge da Supabase la versione PUBBLICATA (funzione menu_public) e la
// mostra con il modello scelto (motore comune in engine/, 27 modelli mdc-001 … mdc-021 e
// mdc-101 … mdc-106, scritte in it/fr/en/es). Nessun dato del menu
// sta in questo repository: si modifica solo dal gestionale.
//   /<slug>               menu pubblicato (in cache ~1 minuto)
//   /anteprima/<token>    anteprima di una bozza (link segreto, mai in cache; ?tema=mdc-XXX per provarla con un altro modello, ?colore=rrggbb con un altro colore)
//   /prova/<codice>       anteprima preparata da Lia per un locale, con "Attiva la prova"
//   /stop/<codice>        disiscrizione dalle email di Lia (pulsante, o "un clic" da Gmail)
//   /prova/<codice>/qr.png QR code dell'anteprima (immagine per le email di Lia)
// =====================================================================
import { qrPng } from './lib/qr-png.js';
import { renderV2 } from '../engine/render.js';
import { isV2, themeFor } from '../engine/themes.js';

const SUPABASE_URL = process.env.SUPABASE_URL || 'https://xzhbyxvlrxemujrqatbl.supabase.co';
// chiave pubblica (publishable): può stare qui, i dati sono protetti dal database
const SUPABASE_KEY = process.env.SUPABASE_PUBLISHABLE_KEY || 'sb_publishable_sfam2xLCQig0550kvfkUdg_yGaU0IA_';
// stesso indirizzo della home, della sitemap e del materiale (dsmenu.it/nomelocale): un solo dominio per Google
const SITE = 'https://dsmenu.it';

// ---------- utilità ----------
const esc = (v) => String(v ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
  .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
const json = (v) => JSON.stringify(v).replace(/</g, '\\u003c').replace(/\u2028/g, '\\u2028').replace(/\u2029/g, '\\u2029');
const num = (v, d = 0) => (typeof v === 'number' && Number.isFinite(v) ? v : d);

async function rpc(fn, args) {
  const r = await fetch(`${SUPABASE_URL}/rest/v1/rpc/${fn}`, {
    method: 'POST',
    headers: { apikey: SUPABASE_KEY, 'Content-Type': 'application/json' },
    body: JSON.stringify(args),
  });
  if (!r.ok) throw new Error(`${fn}: ${r.status} ${await r.text()}`);
  return r.json();
}


// foto e logo dei locali: solo dal contenitore "menu-photos" del nostro Supabase
const PHOTO_RE = new RegExp(`^${SUPABASE_URL.replace(/[.]/g, '\\.')}/storage/v1/object/public/menu-photos/[0-9a-f-]{36}/[A-Za-z0-9_-]{6,40}\\.(webp|jpg|jpeg|png)$`);
const photoOk = (u) => typeof u === 'string' && PHOTO_RE.test(u);

// lingua del menu = lingua del cliente (migrazione 076)
const LANGS = ['it', 'en', 'es', 'pt', 'de', 'fr'];
const menuLang = (r) => (LANGS.includes(r?.lang) ? r.lang : 'it');

// ---------- pagina del menu ----------
// Visite: ogni telefono conta una volta al giorno per menu (la pagina è in cache,
// quindi il conteggio parte dal telefono e non dal server). Niente dati personali.
function viewBeacon(slug) {
  return `<script>(function(){try{var k='dsm-v-'+${json(slug)}+'-'+new Date().toISOString().slice(0,10);if(localStorage.getItem(k))return;localStorage.setItem(k,'1')}catch(e){}
if(/bot|crawl|spider|slurp|preview|lighthouse|headless/i.test(navigator.userAgent||''))return;
setTimeout(function(){try{fetch(${json(SUPABASE_URL)}+'/rest/v1/rpc/menu_view_hit',{method:'POST',keepalive:true,headers:{apikey:${json(SUPABASE_KEY)},'Content-Type':'application/json'},body:JSON.stringify({p_slug:${json(slug)}})}).catch(function(){})}catch(e){}},1500)})();</script>\n`;
}

// ---------- dati strutturati per Google (schema.org): il locale e il suo menu ----------
// Solo dati già visibili nella pagina; prezzi in euro come nei temi; i piatti esauriti restano fuori.
function structuredData(r, url) {
  const i = r.info || {};
  const ok = (u) => typeof u === 'string' && /^https:\/\//.test(u);
  const txt = (v) => String(v ?? '').replace(/\*\*/g, '').replace(/\s+/g, ' ').trim();
  const sections = (Array.isArray(r.data?.sections) ? r.data.sections : []).map((s) => ({
    '@type': 'MenuSection',
    name: txt(s.title),
    hasMenuItem: (Array.isArray(s.items) ? s.items : [])
      .filter((it) => txt(it.name) && !(Array.isArray(it.flags) && it.flags.includes('esaurito')))
      .map((it) => ({
        '@type': 'MenuItem',
        name: txt(it.name),
        ...(txt(it.description) ? { description: txt(it.description) } : {}),
        ...(num(it.price, 0) > 0 ? { offers: { '@type': 'Offer', price: num(it.price, 0).toFixed(2), priceCurrency: 'EUR' } } : {}),
        ...(it.diet === 'vegan' ? { suitableForDiet: 'https://schema.org/VeganDiet' } : it.diet === 'veg' ? { suitableForDiet: 'https://schema.org/VegetarianDiet' } : {}),
      })),
  })).filter((s) => s.name && s.hasMenuItem.length);
  const sameAs = [i.facebook, i.instagram, i.tiktok, i.website].filter(ok);
  const ld = {
    '@context': 'https://schema.org',
    '@type': 'FoodEstablishment',
    '@id': `${url}#locale`,
    name: txt(r.name),
    url,
    ...(photoOk(i.logo) ? { image: i.logo, logo: i.logo } : {}),
    ...(txt(i.phone) ? { telephone: txt(i.phone) } : {}),
    ...(txt(i.address) || txt(r.city) ? { address: { '@type': 'PostalAddress', ...(txt(i.address) ? { streetAddress: txt(i.address) } : {}), ...(txt(r.city) ? { addressLocality: txt(r.city) } : {}) } } : {}),
    ...(sameAs.length ? { sameAs } : {}),
    hasMenu: { '@type': 'Menu', url, inLanguage: menuLang(r), ...(sections.length ? { hasMenuSection: sections } : {}) },
  };
  return `<script type="application/ld+json">${json(ld)}</script>\n`;
}

// ---------- pagina del menu: motore v2 per tutti i modelli ----------
function render(r, { preview = false, lia = null, lang = null, basePath = null } = {}) {
  const theme = themeFor(r.theme);
  let v = renderV2({ ...r, theme }, { theme, lang, preview: preview || !!lia, band: preview && !lia, basePath: basePath || `/${r.slug}` });
  if (!preview && !lia) v = v.replace('</head>', () => `${structuredData(r, `${SITE}/${r.slug}`)}</head>`).replace(/<\/body>/i, () => `${viewBeacon(r.slug)}</body>`);
  if (lia) v = v.replace('</head>', () => `${LIA_CSS}\n</head>`).replace(/<\/body>/i, () => `${liaScript(r, lia)}</body>`);
  return v;
}

// ---------- /prova/<codice>: anteprima di Lia con "Attiva la prova" ----------
const LIA_PRICE = 169;   // dopo la prova, in euro all'anno (come su dsfabio.com)
const LIA_T = {
  fr: { region: 'Activer votre menu', pill: 'Aperçu préparé pour {name}', ready: 'Votre carte digitale est prête',
    sub: '32 jours offerts · sans engagement · sans carte bancaire', cta: 'Activer gratuitement', test: 'APERÇU DE TEST',
    step: 'Dernière étape', title: 'Mettez votre carte en ligne', close: 'Fermer', intro: 'Elle est déjà prête : il ne manque que votre nom.',
    chips: ['En ligne tout de suite', 'QR codes par email', '32 jours offerts', 'Sans carte bancaire'],
    after: `Après l’essai : ${LIA_PRICE} € par an tout compris, seulement si vous décidez de continuer.`,
    edit: 'modifier', address: 'Adresse', postal: 'Code postal', city: 'Ville', name: 'Votre nom et prénom', mobile: 'Portable',
    mobileOpt: 'Portable (facultatif : assistance WhatsApp et rappel avant la fin de l’essai)',
    accept: 'J’accepte les {terms} et la {privacy}.', terms: 'conditions du service', privacy: 'politique de confidentialité',
    send: 'Activer gratuitement maintenant', sending: 'Activation…', trust: '🔒 Aucun paiement aujourd’hui. Vous décidez à la fin de l’essai.',
    open: 'Voir mon menu en ligne', doneTitle: 'Votre menu est en ligne ! 🎉',
    doneText: 'Dans quelques minutes vous recevez par email votre fiche client, puis vos QR codes à imprimer. Bienvenue !',
    errors: { need_name: 'Indiquez votre nom.', need_mobile: 'Indiquez un numéro de téléphone.', need_accept: 'Cochez la case pour accepter les conditions.',
      need_address: 'Complétez l’adresse de votre établissement.', exists: 'Un compte existe déjà avec cette adresse email : répondez simplement à notre message.',
      expired: 'Cet aperçu n’est plus disponible.', busy: 'Trop d’essais : réessayez dans une heure.', test_email: 'Aperçu de test : adresse de test non configurée.',
      network: 'Connexion impossible. Réessayez.', invalid: 'Activation impossible pour le moment. Réessayez ou répondez à notre message.' },
    expiredTitle: 'Aperçu expiré', expiredText: 'Cet aperçu n’est plus disponible. Répondez à notre message pour en recevoir un nouveau.' },
  en: { region: 'Activate your menu', pill: 'Preview made for {name}', ready: 'Your digital menu is ready',
    sub: '32 days free · no commitment · no card needed', cta: 'Activate for free', test: 'TEST PREVIEW',
    step: 'Last step', title: 'Put your menu online', close: 'Close', intro: 'It’s already built: we just need your name.',
    chips: ['Live straight away', 'QR codes by email', '32 days free', 'No card needed'],
    after: `After the trial: €${LIA_PRICE} a year all inclusive, only if you decide to continue.`,
    edit: 'edit', address: 'Address', postal: 'Postcode / Eircode', city: 'Town', name: 'Your full name', mobile: 'Mobile',
    mobileOpt: 'Mobile (optional: WhatsApp support and a reminder before the trial ends)',
    accept: 'I accept the {terms} and the {privacy}.', terms: 'terms of service', privacy: 'privacy policy',
    send: 'Activate for free now', sending: 'Activating…', trust: '🔒 No payment today. You decide at the end of the trial.',
    open: 'See my live menu', doneTitle: 'Your menu is live! 🎉',
    doneText: 'In a few minutes you’ll receive your customer sheet by email, then your QR codes to print. Welcome!',
    errors: { need_name: 'Please enter your name.', need_mobile: 'Please enter a phone number.', need_accept: 'Please tick the box to accept the terms.',
      need_address: 'Please complete your venue’s address.', exists: 'An account already exists with this email: just reply to our message.',
      expired: 'This preview is no longer available.', busy: 'Too many attempts: try again in an hour.', test_email: 'Test preview: test address not set.',
      network: 'Connection failed. Please try again.', invalid: 'Activation not possible right now. Try again or reply to our message.' },
    expiredTitle: 'Preview expired', expiredText: 'This preview is no longer available. Reply to our message to get a new one.' },
  it: { region: 'Attiva il tuo menu', pill: 'Anteprima preparata per {name}', ready: 'Il tuo menu digitale è pronto',
    sub: '32 giorni gratis · senza impegno · senza carta', cta: 'Attiva gratis', test: 'ANTEPRIMA DI PROVA',
    step: 'Ultimo passo', title: 'Metti online il tuo menu', close: 'Chiudi', intro: 'È già pronto: manca solo il tuo nome.',
    chips: ['Online subito', 'QR code via email', '32 giorni gratis', 'Senza carta'],
    after: `Dopo la prova: ${LIA_PRICE} € all’anno tutto compreso, solo se decidi di continuare.`,
    edit: 'modifica', address: 'Indirizzo', postal: 'CAP', city: 'Città', name: 'Nome e cognome', mobile: 'Cellulare',
    mobileOpt: 'Cellulare (facoltativo: assistenza WhatsApp e avviso prima della fine della prova)',
    accept: 'Accetto le {terms} e la {privacy}.', terms: 'condizioni del servizio', privacy: 'privacy',
    send: 'Attiva gratis adesso', sending: 'Attivo…', trust: '🔒 Nessun pagamento oggi. Decidi tu alla fine della prova.',
    open: 'Vedi il mio menu online', doneTitle: 'Il tuo menu è online! 🎉',
    doneText: 'Tra pochi minuti ricevi via email la scheda cliente e poi i QR code da stampare. Benvenuto!',
    errors: { need_name: 'Scrivi il tuo nome.', need_mobile: 'Scrivi un numero di telefono.', need_accept: 'Spunta la casella per accettare le condizioni.',
      need_address: 'Completa l’indirizzo del locale.', exists: 'Esiste già un account con questa email: rispondi al nostro messaggio.',
      expired: 'Questa anteprima non è più disponibile.', busy: 'Troppi tentativi: riprova tra un’ora.', test_email: 'Anteprima di prova: indirizzo di prova non impostato.',
      network: 'Connessione non riuscita. Riprova.', invalid: 'Attivazione non riuscita. Riprova o rispondi al nostro messaggio.' },
    expiredTitle: 'Anteprima scaduta', expiredText: 'Questa anteprima non è più disponibile. Rispondi al nostro messaggio per riceverne una nuova.' },
};
const liaLang = (l) => (LIA_T[l] ? l : 'en');

const LIA_CSS = `<link rel="stylesheet" href="/assets/fonts/syne-manrope.css">
<style>
#lia-bar,#lia-modal{--lia-f:Manrope,-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;--lia-d:Manrope,-apple-system,"Segoe UI",sans-serif;
  --lia-navy:#111c2b;--lia-blue:#2563eb;--lia-blue-d:#1d4ed8;--lia-sky:#38bdf8;--lia-line:#e2e8f0;--lia-soft:#eaf0fd;
  --lia-ink:#111c2b;--lia-mut:#5a6678;font-family:var(--lia-f);-webkit-font-smoothing:antialiased;color-scheme:light}
#lia-bar *,#lia-modal *{box-sizing:border-box;text-shadow:none;letter-spacing:normal;text-transform:none}
#lia-bar{position:sticky;top:0;z-index:2147483000;background:rgba(255,255,255,.96);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);color:var(--lia-navy);border-bottom:1px solid var(--lia-line);box-shadow:0 4px 18px rgba(17,28,43,.08)}
#lia-bar .lia-in{max-width:980px;margin:0 auto;display:flex;align-items:center;gap:12px 14px;padding:8px 16px;text-align:left}
#lia-bar .lia-mark{flex:none;width:30px;height:30px;border-radius:9px;background:var(--lia-navy);display:grid;place-items:center;font:800 11px/1 var(--lia-d);letter-spacing:.02em;color:#fff}
#lia-bar .lia-txt{flex:1;min-width:0;display:flex;flex-wrap:wrap;align-items:baseline;gap:1px 10px}
#lia-bar .lia-pill{flex:0 0 100%;font:700 10.5px/1.2 var(--lia-f);letter-spacing:.08em;text-transform:uppercase;color:var(--lia-blue);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#lia-bar .lia-h{font:700 15px/1.3 var(--lia-d);color:var(--lia-navy);margin:0}
#lia-bar .lia-s{font:500 12.5px/1.3 var(--lia-f);color:var(--lia-mut)}
#lia-bar .lia-cta,#lia-send,#lia-modal .lia-btn{flex:none;position:relative;background:var(--lia-blue);color:#fff;border:0;border-radius:10px;padding:10px 18px;
  font:700 14px/1.1 var(--lia-f);cursor:pointer;text-decoration:none;display:inline-block;transition:background .15s,box-shadow .15s}
#lia-bar .lia-cta:hover,#lia-send:hover,#lia-modal .lia-btn:hover{background:var(--lia-blue-d);box-shadow:0 6px 18px rgba(37,99,235,.28)}
#lia-bar .lia-cta:focus-visible,#lia-send:focus-visible,#lia-modal .lia-btn:focus-visible{outline:3px solid var(--lia-sky);outline-offset:2px}
#lia-bar .lia-test{background:#fff6dd;color:#6b4b00;text-align:center;font:700 10.5px/1 var(--lia-f);letter-spacing:.1em;padding:4px;border-bottom:1px solid #f1e2b0}
@media (max-width:640px){#lia-bar .lia-in{padding:7px 12px;gap:10px}#lia-bar .lia-mark,#lia-bar .lia-pill,#lia-bar .lia-s{display:none}#lia-bar .lia-h{font-size:14px}#lia-bar .lia-cta{padding:9px 14px;font-size:13.5px}}
#lia-modal{position:fixed;inset:0;z-index:2147483001;background:rgba(17,28,43,.55);-webkit-backdrop-filter:blur(4px);backdrop-filter:blur(4px);display:grid;place-items:center;padding:14px;color:var(--lia-ink)}
#lia-modal[hidden]{display:none}
#lia-modal .lia-box{position:relative;background:#fff;border-radius:22px;max-width:440px;width:100%;max-height:94vh;overflow:auto;box-shadow:0 30px 80px rgba(17,28,43,.4);text-align:left;font-size:15px;line-height:1.5}
#lia-modal .lia-box::before{content:"";display:block;height:3px;background:var(--lia-blue);border-radius:22px 22px 0 0}
#lia-modal .lia-top{padding:20px 24px 4px}
#lia-modal .lia-step{display:inline-block;font:800 11px/1 var(--lia-f);letter-spacing:.1em;text-transform:uppercase;color:var(--lia-blue);background:var(--lia-soft);border-radius:999px;padding:6px 10px;margin-bottom:10px}
#lia-modal .lia-top h2{margin:0 0 4px;font:800 21px/1.2 var(--lia-d);letter-spacing:-.01em;color:var(--lia-ink)}#lia-modal .lia-top p{margin:0;color:var(--lia-mut)}
#lia-modal .lia-x{position:absolute;top:14px;right:14px;background:#eef2f8;border:0;width:34px;height:34px;border-radius:50%;font-size:20px;line-height:1;cursor:pointer;color:#475569}
#lia-modal .lia-body{padding:14px 24px 22px}
#lia-modal .lia-chips{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 14px;padding:0;list-style:none}
#lia-modal .lia-chips li{font:700 12.5px/1 var(--lia-f);color:#1e3a8a;background:var(--lia-soft);border:1px solid #d5e0f5;border-radius:999px;padding:7px 10px}
#lia-modal .lia-chips li::before{content:"✓ ";color:var(--lia-blue)}
#lia-modal .lia-sum{background:#f6f8fb;border:1px solid #e2e8f0;border-radius:14px;padding:11px 13px;margin-bottom:4px;font-size:14px;color:#475569}
#lia-modal .lia-sum b{color:var(--lia-ink)}
#lia-modal .lia-link{background:none;border:0;color:var(--lia-blue);text-decoration:underline;padding:0;margin-top:4px;cursor:pointer;font-family:var(--lia-f);font-size:13px;font-weight:600}
#lia-modal label{display:block;font-weight:700;font-size:14px;margin:12px 0 5px;color:var(--lia-ink)}
#lia-modal input:not([type=checkbox]){width:100%;border:1.5px solid #cbd5e1;border-radius:12px;padding:12px 13px;font-family:var(--lia-f);font-size:16px;color:var(--lia-ink);background:#fff;transition:border-color .15s,box-shadow .15s}
#lia-modal input:not([type=checkbox]):focus{outline:0;border-color:var(--lia-blue);box-shadow:0 0 0 4px rgba(37,99,235,.16)}
#lia-modal .lia-row{display:grid;grid-template-columns:1fr 2fr;gap:10px}
#lia-modal .lia-ck{display:flex;gap:10px;align-items:flex-start;font-weight:500;font-size:13px;color:var(--lia-mut);margin:14px 0}
#lia-modal .lia-ck input{width:18px;height:18px;margin-top:1px;accent-color:#2563eb;flex:none}#lia-modal .lia-ck a{color:var(--lia-blue)}
#lia-modal .lia-err{background:#fff1f2;color:#be123c;border-radius:10px;padding:9px 12px;margin:0 0 10px;font-size:14px}
#lia-send{width:100%;padding:16px 20px;font-size:16px}#lia-send[disabled]{opacity:.6;transform:none}
#lia-modal .lia-trust{text-align:center;font-size:13px;color:var(--lia-mut);margin:10px 0 0}
#lia-modal .lia-after{text-align:center;font-size:12px;color:#8794a8;margin:4px 0 0}
#lia-modal .lia-done{text-align:center;padding:6px 0 4px}#lia-modal .lia-done h2{font:800 22px/1.25 var(--lia-d);margin:6px 0 8px}#lia-modal .lia-done .lia-btn{margin-top:14px}
</style>`;

function liaScript(r, lia) {
  const lang = liaLang(r.lang);
  const site = lang === 'it' ? 'https://dsfabio.com/' : `https://dsfabio.com/${lang}/`;
  const data = { t: LIA_T[lang], name: r.name, lead: r.lead || {}, test: !!r.test, token: lia.token, sb: SUPABASE_URL, key: SUPABASE_KEY,
    terms: `${site}privacy#terms`, privacy: `${site}privacy` };
  return `<script>window.__LIA = ${json(data)};</script>\n<script src="/assets/lia-prova.js" defer></script>\n`;
}

// ---------- menu in pausa (abbonamento sospeso) ----------
// Un assaggio del menu sfocato sotto un messaggio gentile; il titolare può
// riattivarlo da qui: codice cliente → pagamento → torna online da solo.
function pausedPage(r) {
  let h;
  try {
    h = render(r);
  } catch {
    return simplePage(`${r.name}`, 'Il menu digitale è momentaneamente in pausa. Chiedi pure al personale: ti aspettiamo!', 200).html;
  }
  const n = esc(r.name);
  const contact = /^[^@\s<>"]+@[^@\s<>"]+$/.test(String(r.contact || '')) ? r.contact : 'info@dsfabio.com';
  const overlay = `
<style>
html,body{overflow:hidden!important;height:100%!important}
body>*:not(#dsm-pause){filter:blur(7px) saturate(.8);pointer-events:none!important;user-select:none!important}
#dsm-pause{position:fixed;inset:0;z-index:2147483000;display:grid;place-items:center;padding:20px;
  background:rgba(250,246,238,.55);font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif;color:#2b2420;
  -webkit-backdrop-filter:blur(2px);backdrop-filter:blur(2px);overflow:auto}
#dsm-pause *{box-sizing:border-box;text-shadow:none;font-family:inherit;text-transform:none;letter-spacing:normal;-webkit-text-stroke:0;filter:none;opacity:1;transform:none;animation:none;visibility:visible}
#dsm-pause *::before,#dsm-pause *::after{content:none!important}
#dsm-pause .dsm-card{width:100%;max-width:400px;background:#fffdf9;border-radius:22px;padding:28px 24px 22px;text-align:center;
  box-shadow:0 18px 50px rgba(43,36,32,.22),0 2px 6px rgba(43,36,32,.08)}
#dsm-pause .ico{width:56px;height:56px;margin:0 auto 12px;border-radius:50%;display:grid;place-items:center;background:#f3ebdd;font-size:26px}
#dsm-pause h1{font-size:1.35rem;line-height:1.25;margin:0 0 8px;font-weight:700;letter-spacing:-.01em;color:#2b2420;background:none;padding:0}
#dsm-pause p{margin:0;color:#6b5f57;display:block;-webkit-line-clamp:unset;overflow:visible}
#dsm-pause .sep{height:1px;background:#eee4d6;margin:20px 0 16px}
#dsm-pause .own{font-size:.93rem}
#dsm-pause button,#dsm-pause input{font:inherit}
#dsm-pause .btn{display:block;width:100%;margin-top:12px;border:0;border-radius:12px;padding:13px 16px;font-weight:700;cursor:pointer;
  background:#2b2420;color:#fff}
#dsm-pause .btn:disabled{opacity:.6;cursor:default}
#dsm-pause .link{background:none;border:0;color:#8a5a2b;font-weight:600;text-decoration:underline;cursor:pointer;padding:4px}
#dsm-pause form{margin-top:12px;text-align:left}
#dsm-pause label{display:block;font-size:.85rem;font-weight:600;margin-bottom:6px}
#dsm-pause input{width:100%;box-sizing:border-box;border:1.5px solid #ddd0bf;border-radius:12px;padding:12px 14px;font-size:1.1rem;
  letter-spacing:.12em;text-transform:uppercase;background:#fff;color:#2b2420}
#dsm-pause input:focus{outline:none;border-color:#8a5a2b;box-shadow:0 0 0 3px rgba(138,90,43,.15)}
#dsm-pause .hint{font-size:.8rem;color:#8b7f76;margin-top:6px}
#dsm-pause .hello{font-weight:700;color:#8a5a2b;margin-bottom:4px!important}
#dsm-pause .lead{margin:0 0 14px!important}
#dsm-pause form h1,#dsm-pause #dsm-renew h1{text-align:left}
#dsm-pause .back{display:block;margin:12px auto 0;font-weight:500;color:#8b7f76;position:static;backface-visibility:visible;-webkit-backface-visibility:visible;background:none;padding:4px;width:auto;height:auto;inset:auto}
#dsm-pause .perks{list-style:none;padding:0;margin:0 0 16px;display:grid;gap:8px}
#dsm-pause .perks li{position:relative;padding-left:28px;color:#4b403a;font-size:.95rem;line-height:1.4}
#dsm-pause .perks li::before{content:"✓"!important;position:absolute;left:0;top:0;width:20px;height:20px;border-radius:50%;background:#e7f6ec;color:#1f7a3a;font-weight:800;font-size:12px;display:grid;place-items:center}
#dsm-pause .price{color:#2b2420;text-align:center;border:1.5px solid #eadfce;border-radius:14px;padding:12px;margin-bottom:4px;background:#fffaf2}
#dsm-pause .price b{font-size:1.9rem;color:#2b2420}
#dsm-pause .price span{color:#6b5f57}
#dsm-pause .price small{display:block;color:#8a5a2b;font-weight:600;font-size:.85rem;margin-top:2px}
#dsm-pause .btn-go{background:#1f7a3a;font-size:1.05rem;padding:15px 16px}
#dsm-pause .trust{text-align:center;margin-top:10px}
#dsm-pause #dsm-renew{text-align:left}
#dsm-pause a.btn{text-decoration:none;text-align:center;box-sizing:border-box}
#dsm-pause .err{color:#b42318;font-size:.88rem;margin-top:8px}
#dsm-pause .ok{color:#1f7a3a;font-size:.88rem;margin-top:8px}
#dsm-pause .by{margin-top:18px;font-size:.75rem;color:#a0948a}
#dsm-pause .by a{color:inherit}
#dsm-pause p.own a{color:#8a5a2b;font-weight:700}
</style>
<div id="dsm-pause" role="dialog" aria-modal="true" aria-labelledby="dsm-pause-t">
  <div class="dsm-card">
    <div class="ico" aria-hidden="true" id="dsm-ico">🍽️</div>
    <div id="dsm-guest">
      <h1 id="dsm-pause-t">${r.ended ? 'Il menu digitale non è più attivo' : 'Il menu digitale è in pausa'}</h1>
      <p>Il menu di <strong>${n}</strong> ${r.ended ? 'non è più disponibile online' : 'al momento non è disponibile online'}. Chiedi pure al personale: sarà felice di aiutarti!</p>
      <div class="sep"></div>
      ${r.service
        // pausa per un problema del servizio: niente pagamento, il titolare contatta l'assistenza
        ? `<p class="own">Sei il titolare? Per riattivarlo contatta l'assistenza: <a href="mailto:${esc(contact)}">${esc(contact)}</a></p>`
        : r.ended
          // disdetta: niente richiesta di pagamento in vista, ma il titolare può ripartire quando vuole
          ? '<button type="button" class="link" id="dsm-open">Sei il titolare e vuoi riattivarlo?</button>'
          : '<button type="button" class="link" id="dsm-open">Sei il titolare? Area riservata</button>'}
    </div>
    <div class="own">
      <form id="dsm-form" hidden novalidate>
        <h1>Area titolare</h1>
        <p class="lead">Inserisci il codice cliente per riattivare il menu di <strong>${n}</strong>.</p>
        <label for="dsm-code">Codice cliente</label>
        <input id="dsm-code" name="code" autocomplete="off" autocapitalize="characters" spellcheck="false" maxlength="12" required>
        <div class="hint">Lo trovi sulla scheda cliente che ti abbiamo consegnato.</div>
        <div class="err" id="dsm-err" role="alert" hidden></div>
        <button type="submit" class="btn" id="dsm-go">Continua</button>
        <button type="button" class="link back" id="dsm-back">← Torna indietro</button>
      </form>
      <div id="dsm-renew" hidden>
        <p class="hello" id="dsm-hello"></p>
        <h1>Riattiva il tuo menu in un minuto</h1>
        <p class="lead" id="dsm-why"></p>
        <ul class="perks">
          <li><b>Torna online subito</b>, appena il pagamento è confermato</li>
          <li><b>Stessi QR sui tavoli</b>: niente da ristampare</li>
          <li><b>Piatti, prezzi e foto salvati</b>: ritrovi tutto com'era</li>
          <li><b>Aggiornamenti del menu inclusi</b> per tutto l'anno</li>
        </ul>
        <div class="price" id="dsm-price" hidden><b id="dsm-price-y"></b><span> / anno</span><small id="dsm-price-m"></small></div>
        <a class="btn btn-go" id="dsm-pay" href="#">Riattiva ora il menu</a>
        <div class="hint trust">🔒 Pagamento sicuro con Stripe · ricevuta via email</div>
      </div>
    </div>
    <div class="by">Menu digitale by <a href="https://dsfabio.com" target="_blank" rel="noopener">DS Service</a> · <a href="https://dsfabio.com/assistenza" target="_blank" rel="noopener">Assistenza</a></div>
  </div>
</div>
<script>
(function () {
  var SLUG = ${json(r.slug)}, SB = ${json(SUPABASE_URL)}, KEY = ${json(SUPABASE_KEY)};
  var $ = function (id) { return document.getElementById(id); };
  Array.prototype.forEach.call(document.body.children, function (el) {
    if (el.id !== 'dsm-pause' && el.tagName !== 'SCRIPT' && el.tagName !== 'STYLE') { el.setAttribute('aria-hidden', 'true'); el.inert = true; }
  });
  if (!$('dsm-open')) return; // pausa per un problema del servizio: nessuna area titolare
  // il messaggio per i clienti del locale resta solo nella prima schermata
  $('dsm-open').addEventListener('click', function () {
    $('dsm-guest').hidden = true; $('dsm-ico').textContent = '🔑'; $('dsm-form').hidden = false; $('dsm-code').focus();
  });
  $('dsm-back').addEventListener('click', function () {
    $('dsm-form').hidden = true; $('dsm-guest').hidden = false; $('dsm-ico').textContent = '🍽️'; err('');
  });
  function err(t) { var e = $('dsm-err'); e.textContent = t || ''; e.hidden = !t; }
  $('dsm-form').addEventListener('submit', function (ev) {
    ev.preventDefault(); err('');
    var code = $('dsm-code').value.replace(/[^A-Za-z0-9]/g, '').toUpperCase();
    if (code.length < 6) return err('Inserisci il codice cliente.');
    var b = $('dsm-go'); b.disabled = true; b.textContent = 'Un attimo…';
    function reset() { b.disabled = false; b.textContent = 'Continua'; }
    fetch(SB + '/rest/v1/rpc/menu_reactivate', {
      method: 'POST', headers: { apikey: KEY, 'Content-Type': 'application/json' },
      body: JSON.stringify({ p_slug: SLUG, p_code: code })
    }).then(function (r) { return r.json(); }).then(function (d) {
      if (d && d.ok && d.pay_url) {
        // solo ora, con il codice giusto, si parla di scadenza e pagamento
        $('dsm-form').hidden = true; $('dsm-renew').hidden = false; $('dsm-ico').textContent = '🚀';
        $('dsm-hello').textContent = 'Ciao' + (d.name ? ' ' + d.name : '') + '!';
        $('dsm-why').textContent = 'Il menu di ' + (d.business || 'questo locale') + ' è in pausa'
          + (d.expired ? ' dal ' + d.expired : '') + ': in questo momento i tuoi clienti al tavolo non lo vedono.';
        $('dsm-pay').href = d.pay_url;
        var cents = d.price ? Math.round(parseFloat(String(d.price).replace(/[^0-9,]/g, '').replace(',', '.')) * 100) : 0;
        if (cents > 0) {
          var eur = function (c) { return (c / 100).toFixed(2).replace('.', ',').replace(',00', '') + ' €'; };
          $('dsm-price-y').textContent = eur(cents);
          var day = Math.ceil(cents / 365);
          $('dsm-price-m').textContent = 'meno di ' + (day < 100 ? day + ' centesimi' : eur(day)) + ' al giorno';
          $('dsm-price').hidden = false;
          $('dsm-pay').textContent = 'Riattiva ora · ' + eur(cents) + ' / anno';
        }
        $('dsm-pay').focus();
        return;
      }
      if (d && d.ok && d.active) { b.textContent = 'Il menu è già attivo: ricarico…'; setTimeout(function () { location.reload(); }, 1500); return; }
      err((d && d.message) || 'Non è stato possibile continuare. Riprova.'); reset();
    }).catch(function () { err('Connessione non riuscita. Riprova.'); reset(); });
  });
})();
</script>
`;
  return h.replace(/<meta name="robots"[^>]*>/, '<meta name="robots" content="noindex, nofollow">')
    .replace(/<title>[\s\S]*?<\/title>/, () => `<title>${n} · Menu in pausa</title>`)
    .replace(/<link rel="canonical"[^>]*>\n?/, '')
    .replace(/<\/body>/i, () => `${overlay}</body>`);
}

// menu non ancora pubblicato: avviso nella lingua del menu / del cliente
const PREPARING = {
  it: 'Il menu digitale è in preparazione: sarà online a breve.',
  en: 'The digital menu is being prepared: it will be online soon.',
  es: 'El menú digital está en preparación: estará online muy pronto.',
  pt: 'O menu digital está a ser preparado: estará online em breve.',
  de: 'Die digitale Speisekarte wird gerade vorbereitet: Sie ist bald online.',
  fr: 'Le menu digital est en préparation : il sera bientôt en ligne.',
};

function simplePage(title, text, status, robots = 'noindex', lang = 'it') {
  return { status, html: `<!doctype html><html lang="${esc(lang)}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="${robots}">
<title>${esc(title)}</title><link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#f6f1e7;color:#2b2420;
font:17px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Arial,sans-serif;padding:24px;text-align:center}
main{max-width:440px}h1{font-size:1.5rem;margin:0 0 10px}p{margin:0;color:#6b5f57}</style></head>
<body><main><h1>${esc(title)}</h1><p>${text}</p></main></body></html>` };
}

// ---------- /stop/<codice>: disiscrizione dalle email di Lia ----------
// GET mostra un pulsante (i controlli antivirus delle email aprono i link da soli:
// non si disiscrive nessuno per sbaglio); POST disiscrive (pulsante o "un clic" di Gmail).
const STOP_T = {
  fr: { title: 'Ne plus recevoir nos messages', text: 'Confirmez et nous ne vous écrirons plus.', btn: 'Me désinscrire',
    done: 'C’est fait', doneText: 'Vous ne recevrez plus nos messages. Désolés pour le dérangement.', bad: 'Lien non valide.' },
  en: { title: 'Stop receiving our emails', text: 'Confirm and we will not write to you again.', btn: 'Unsubscribe',
    done: 'Done', doneText: 'You will not receive any more emails from us. Sorry for the bother.', bad: 'This link is not valid.' },
  it: { title: 'Non ricevere più i nostri messaggi', text: 'Conferma e non ti scriveremo più.', btn: 'Disiscrivimi',
    done: 'Fatto', doneText: 'Non riceverai più i nostri messaggi. Scusa il disturbo.', bad: 'Link non valido.' },
};
function stopPage(token, state, lang) {
  const t = STOP_T[lang] || STOP_T.fr;
  if (state === 'done') return simplePage(t.done, esc(t.doneText), 200, 'noindex', lang);
  if (state === 'bad') return simplePage(t.title, esc(t.bad), 404, 'noindex', lang);
  // pagina bilingue francese/inglese: la lingua del locale qui non si conosce ancora
  const fr = STOP_T.fr; const en = STOP_T.en;
  const form = `<form method="post" action="/stop/${esc(token)}" style="margin-top:18px"><button type="submit" style="background:#0f766e;color:#fff;border:0;border-radius:999px;padding:12px 22px;font:700 16px/1.2 inherit;cursor:pointer">${esc(fr.btn)} · ${esc(en.btn)}</button></form>`;
  return simplePage(`${fr.title} · ${en.title}`, `${esc(fr.text)}<br>${esc(en.text)}${form}`, 200, 'noindex', 'fr');
}

export default async function handler(req, res) {
  const q = new URL(req.url, 'http://x').searchParams;
  const slug = String(q.get('slug') || '').toLowerCase();
  const token = String(q.get('preview') || '');
  const liaToken = String(q.get('lia') || '');
  // lingua scelta dal selettore dei menu v2 (?lang=fr); gli altri modelli la ignorano
  const lang = ['it', 'fr', 'en', 'es'].includes(q.get('lang')) ? q.get('lang') : null;
  let out;
  // QR dell'anteprima per le email: solo il codice nell'URL, nessuna chiamata al database
  if (q.has('liaqr')) {
    const t = String(q.get('liaqr') || '');
    if (!/^[0-9a-f]{32}$/.test(t)) { res.statusCode = 404; return res.end(); }
    res.statusCode = 200;
    res.setHeader('Content-Type', 'image/png');
    res.setHeader('Cache-Control', 'public, max-age=31536000, immutable');
    res.setHeader('X-Robots-Tag', 'noindex, nofollow');
    return res.end(qrPng(`https://www.dsmenu.it/prova/${t}`));
  }
  try {
    if (q.has('stop')) {
      const stopToken = String(q.get('stop') || '');
      res.setHeader('Cache-Control', 'no-store');
      res.setHeader('X-Robots-Tag', 'noindex, nofollow');
      if (!/^[0-9a-f]{32}$/.test(stopToken)) out = stopPage('', 'bad', 'fr');
      else if (req.method === 'POST') {
        const r = await rpc('lia_unsubscribe', { p_token: stopToken });
        out = stopPage(stopToken, r && r.ok ? 'done' : 'bad', (r && r.lang) || 'fr');
      } else out = stopPage(stopToken, 'ask', 'fr');
    } else if (q.has('lia')) {
      res.setHeader('Cache-Control', 'no-store');
      res.setHeader('X-Robots-Tag', 'noindex, nofollow');
      if (!/^[0-9a-f]{32}$/.test(liaToken)) out = simplePage('Menu', 'Le lien n’est pas valide. · The link is not valid.', 404);
      else {
        const r = await rpc('lia_preview_public', { p_token: liaToken });
        if (r.state === 'activated' && r.slug) {
          res.statusCode = 302;
          res.setHeader('Location', `/${r.slug}`);
          return res.end();
        }
        const t = LIA_T[liaLang(r.lang)];
        out = r.state === 'preview' ? { status: 200, html: render(r, { preview: true, lia: { token: liaToken }, lang, basePath: `/prova/${liaToken}` }) }
          : simplePage(t.expiredTitle, esc(t.expiredText), r.state === 'expired' ? 410 : 404, 'noindex', liaLang(r.lang));
      }
    } else if (token) {
      if (!/^[0-9a-f-]{36}$/i.test(token)) out = simplePage('Anteprima non trovata', 'Il link non è valido.', 404);
      else {
        const r = await rpc('menu_preview', { p_token: token });
        // ?tema=mdc-XXX: la stessa bozza con un altro modello (anteprima nel gestionale)
        if (isV2(q.get('tema'))) r.theme = q.get('tema');
        // ?colore=rrggbb (o «no»): il colore del locale non ancora salvato (dati del locale nel gestionale)
        const col = String(q.get('colore') || '').replace(/^#/, '').toLowerCase();
        if (/^[0-9a-f]{6}$/.test(col)) r.info = { ...(r.info || {}), color: `#${col}` };
        else if (col === 'no' && r.info) { r.info = { ...r.info }; delete r.info.color; }
        out = r.state === 'preview' ? { status: 200, html: render(r, { preview: true, lang, basePath: `/anteprima/${token}` }) }
          : simplePage('Anteprima non disponibile', 'Questa anteprima non esiste più: probabilmente è già stata pubblicata o sostituita.', 404);
      }
      res.setHeader('Cache-Control', 'no-store');
      res.setHeader('X-Robots-Tag', 'noindex, nofollow');
    } else if (!/^[a-z0-9](?:[a-z0-9-]{0,58}[a-z0-9])?$/.test(slug)) {
      out = simplePage('Menu non trovato', 'Controlla l\'indirizzo o inquadra di nuovo il QR code.', 404);
    } else {
      const r = await rpc('menu_public', { p_slug: slug });
      if (r.state === 'moved') {
        res.setHeader('Cache-Control', 'public, s-maxage=300');
        res.statusCode = 301;
        res.setHeader('Location', `/${r.slug}`);
        return res.end();
      }
      if (r.state === 'ok') out = { status: 200, html: render(r, { lang }) };
      else if (r.state === 'paused') out = { status: 200, html: pausedPage(r) };
      else if (r.state === 'empty') {
        const lang = PREPARING[r.lang] ? r.lang : 'it';
        out = simplePage(`${r.name}`, PREPARING[lang], 200, 'noindex', lang);
      }
      else out = simplePage('Menu non trovato', 'Controlla l\'indirizzo o inquadra di nuovo il QR code.', 404);
      // in cache 60 s: una modifica pubblicata è online entro circa un minuto
      res.setHeader('Cache-Control', 'public, max-age=0, s-maxage=60, stale-while-revalidate=600');
    }
  } catch (err) {
    console.error(err);
    out = simplePage('Menu momentaneamente non raggiungibile', 'Riprova tra qualche istante.', 503);
    res.setHeader('Cache-Control', 'no-store');
  }
  res.statusCode = out.status;
  res.setHeader('Content-Type', 'text/html; charset=utf-8');
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.end(out.html);
}

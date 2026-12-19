// =====================================================================
// Icone dei menu v2: disegnate apposta, a tratto, 24×24, colore = testo.
// Gli allergeni hanno sempre anche il nome scritto (title / scheda del piatto).
// =====================================================================

const svg = (body, extra = '') => `<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"${extra}>${body}</svg>`;

export const ALLERGEN_ICONS = {
  // spiga
  glutine: svg('<path d="M12 21V8"/><path d="M12 8c-2.4-.4-3.6-2-3.6-4.4C10.8 4 12 5.6 12 8z"/><path d="M12 8c2.4-.4 3.6-2 3.6-4.4C13.2 4 12 5.6 12 8z"/><path d="M12 12.5c-2.6-.2-4-1.8-4.2-4.2 2.6.2 4 1.8 4.2 4.2zM12 12.5c2.6-.2 4-1.8 4.2-4.2-2.6.2-4 1.8-4.2 4.2zM12 17c-2.6-.2-4-1.8-4.2-4.2 2.6.2 4 1.8 4.2 4.2zM12 17c2.6-.2 4-1.8 4.2-4.2-2.6.2-4 1.8-4.2 4.2z"/>'),
  // gambero
  crostacei: svg('<path d="M18.5 6.5C14 4 7 5.5 5.5 11c-1 3.7 1.5 7 5 7.5"/><path d="M18.5 6.5c.6 3.8-2 7-5.8 7.4-2 .2-3.4 1.3-3.7 3.1"/><path d="M10.5 18.5 8 21M10.5 18.5 12.6 21"/><path d="M18.5 6.5 21 3M17 5.6 18 2.5"/><path d="M9 9.3l2 1.5M8 12.6l2.3.6"/>'),
  uova: svg('<path d="M12 3c-3.6 0-6.2 5.4-6.2 9.6A6.2 6.2 0 0 0 12 19a6.2 6.2 0 0 0 6.2-6.4C18.2 8.4 15.6 3 12 3z" transform="translate(0 1)"/>'),
  pesce: svg('<path d="M2.5 12c3-4.2 6.6-6 10.2-6 3.8 0 6.8 2.3 8.3 6-1.5 3.7-4.5 6-8.3 6-3.6 0-7.2-1.8-10.2-6z"/><path d="M2.5 12 1 7.8M2.5 12 1 16.2"/><path d="M13.6 8.2c1 2.4 1 5.2 0 7.6"/><circle cx="17.2" cy="11" r="1" fill="currentColor" stroke="none"/>'),
  arachidi: svg('<path d="M9.2 3.5c2.6 0 4.2 2 3.9 4.3-.2 1.3.4 2.2 1.6 2.6 2.5.8 3.8 3 3.2 5.6-.6 2.7-3.3 4.4-6 3.7-2.2-.6-3.4-2.4-3.3-4.6.1-1.3-.5-2.1-1.7-2.6C4.6 11.6 3.6 9.5 4.3 7.2c.6-2.2 2.6-3.7 4.9-3.7z"/><path d="M8 7.2h.01M10.4 6.2h.01M15 15.4h.01M13.2 17.2h.01" stroke-width="2.2"/>'),
  // baccello di soia
  soia: svg('<path d="M5 19c-1.6-3.2.4-7.6 4.4-10.4C13.4 5.8 17.6 4.4 20 5c.6 2.4-.8 6.6-3.6 10.6C13.6 19.6 8.2 20.6 5 19z"/><circle cx="9" cy="15" r="1.6"/><circle cx="12.4" cy="11.6" r="1.6"/><circle cx="15.8" cy="8.2" r="1.6"/>'),
  // bottiglia del latte
  latte: svg('<path d="M9.5 3h5M10 3v3L7.5 9.5V20a1 1 0 0 0 1 1h7a1 1 0 0 0 1-1V9.5L14 6V3"/><path d="M7.5 13h9"/>'),
  // noce
  frutta: svg('<path d="M12 4c4.4 0 7.5 3.4 7.5 8s-3.1 8-7.5 8-7.5-3.4-7.5-8 3.1-8 7.5-8z"/><path d="M12 4v16"/><path d="M8 8.5c1.4.6 1.4 2 0 2.6s-1.4 2 0 2.6M16 10.5c-1.4.6-1.4 2 0 2.6s1.4 2 0 2.6"/>'),
  // gambi di sedano
  sedano: svg('<path d="M8 21c-.6-4.8-.6-8.6 0-12M12 21c-.3-5-.3-9 0-12M16 21c.6-4.8.6-8.6 0-12"/><path d="M8 9c-2.2-.6-3.3-2.4-3-5 2 .3 3.2 1.6 3 5zM12 9c-1.4-1.4-1.6-3.4-.2-6 1.6 2 1.6 4 .2 6zM16 9c-.2-3.4 1-4.7 3-5 .3 2.6-.8 4.4-3 5z"/>'),
  // vasetto di senape
  senape: svg('<path d="M8 8h8l1 12a1 1 0 0 1-1 1H8a1 1 0 0 1-1-1z"/><path d="M9 8V5.5h6V8M12 5.5V3"/><path d="M9.6 14.2c1.6-1.4 3.2 1.4 4.8 0"/>'),
  // semi di sesamo
  sesamo: svg('<path d="M8 5.5c1.8 1.2 1.8 4.8 0 6-1.8-1.2-1.8-4.8 0-6zM16 6c1.8 1.2 1.8 4.8 0 6-1.8-1.2-1.8-4.8 0-6zM12 12.5c1.8 1.2 1.8 4.8 0 6-1.8-1.2-1.8-4.8 0-6z"/>'),
  // bicchiere di vino
  solfiti: svg('<path d="M7.5 3h9l.3 3.6a4.8 4.8 0 0 1-9.6 0z"/><path d="M12 11.4V20M8.5 20h7"/><path d="M7.7 6.5h8.6"/>'),
  // fiore di lupino
  lupini: svg('<path d="M12 21V10"/><path d="M12 4.5c1.2.5 1.2 2 0 2.5-1.2-.5-1.2-2 0-2.5zM9.6 8c1.3 0 1.9 1.4 1 2.3-1.3 0-1.9-1.4-1-2.3zM14.4 8c.9.9.3 2.3-1 2.3-.9-.9-.3-2.3 1-2.3zM9.2 12c1.3.1 1.8 1.5.9 2.4-1.3-.1-1.8-1.5-.9-2.4zM14.8 12c.9.9.4 2.3-.9 2.4-.9-.9-.4-2.3.9-2.4z"/><path d="M12 18c-1.8-.2-3.2-1.2-3.6-3M12 18c1.8-.2 3.2-1.2 3.6-3"/>'),
  // conchiglia
  molluschi: svg('<path d="M12 20 4.6 11.4C4 7 7.4 4 12 4s8 3 7.4 7.4z"/><path d="M12 20V4.5M12 20 8.2 5M12 20l3.8-15M12 20 5.4 8M12 20l6.6-12"/><path d="M10 20h4"/>'),
};

// icone dell'interfaccia
export const UI_ICONS = {
  search: svg('<circle cx="10.5" cy="10.5" r="6"/><path d="m15 15 5.5 5.5"/>'),
  filter: svg('<path d="M4 6h16M7 12h10M10 18h4"/>'),
  close: svg('<path d="M6 6l12 12M18 6 6 18"/>'),
  // condividi: freccia che esce da un vassoio (il gesto di condivisione che tutti riconoscono), a tratto sottile
  share: svg('<path d="M12 15.5V4"/><path d="m8 8 4-4 4 4"/><path d="M5.5 11.5v6.8c0 .9.7 1.7 1.7 1.7h9.6c1 0 1.7-.8 1.7-1.7v-6.8"/>').replace('stroke-width="1.6"', 'stroke-width="1.5"'),
  plus: svg('<path d="M12 5v14M5 12h14"/>'),
  check: svg('<path d="m5 12.5 4.5 4.5L19 7.5"/>'),
  // cuore «mi piace»: vuoto e pieno (rosso quando il piatto è nella mia scelta)
  heart: svg('<path d="M12 20.3S3.5 15.2 3.5 9.2A4.4 4.4 0 0 1 12 7a4.4 4.4 0 0 1 8.5 2.2c0 6-8.5 11.1-8.5 11.1z"/>'),
  heartFill: '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="currentColor"><path d="M12 20.3S3.5 15.2 3.5 9.2A4.4 4.4 0 0 1 12 7a4.4 4.4 0 0 1 8.5 2.2c0 6-8.5 11.1-8.5 11.1z"/></svg>',
  minus: svg('<path d="M5 12h14"/>'),
  globe: svg('<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.4 3.4 5.2 3.4 8.5s-1 6.1-3.4 8.5c-2.4-2.4-3.4-5.2-3.4-8.5s1-6.1 3.4-8.5z"/>'),
  phone: svg('<path d="M6.6 3.5 9 4l1.2 4-2 1.6a12 12 0 0 0 6.2 6.2l1.6-2 4 1.2.5 2.4c-.2 1.8-1.7 3.1-3.5 3A16 16 0 0 1 3.6 7c-.1-1.8 1.2-3.3 3-3.5z"/>'),
  pin: svg('<path d="M12 21s-6.5-6.1-6.5-11.2a6.5 6.5 0 0 1 13 0C18.5 14.9 12 21 12 21z"/><circle cx="12" cy="9.8" r="2.3"/>'),
  star: svg('<path d="m12 3.8 2.5 5.1 5.6.8-4 3.9 1 5.6-5.1-2.7-5 2.7 1-5.6-4.1-3.9 5.6-.8z"/>'),
  web: svg('<path d="M10 14a4.2 4.2 0 0 0 6 0l3-3a4.2 4.2 0 0 0-6-6l-1 1"/><path d="M14 10a4.2 4.2 0 0 0-6 0l-3 3a4.2 4.2 0 0 0 6 6l1-1"/>'),
  leaf: svg('<path d="M5 19C5 10 10 5 20 4c-.5 9.5-5.5 15-15 15z"/><path d="M5 19c3-4 6-7 10-9.5"/>'),
  chili: svg('<path d="M15 6.5c-1.6 0-2.6 1.2-3 3-1 4.6-3.6 8-8 9.5 6 1.6 12.6-1 14-7 .6-3-.8-5.5-3-5.5z"/><path d="M15 6.5c0-1.6.8-3 2.5-3.5"/>'),
  list: svg('<path d="M9 6h11M9 12h11M9 18h11"/><path d="M4.5 6h.01M4.5 12h.01M4.5 18h.01" stroke-width="2.6"/>'),
  clock: svg('<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>'),
};

export const SOCIAL_ICONS = {
  facebook: '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M9.1 23.7v-8H6.6V12h2.5v-1.6c0-4.1 1.9-6 5.9-6l1.6.1v3.3h-1.3c-1.6 0-2.1.6-2.1 2.1V12h3.3l-.6 3.7h-2.7v8a12 12 0 1 0-4.1 0z"/></svg>',
  instagram: svg('<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".6" fill="currentColor"/>'),
  tiktok: '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M16.6 2h-3.3v13.2a2.9 2.9 0 1 1-2.9-2.9c.3 0 .6 0 .9.1V9a6.3 6.3 0 1 0 5.3 6.2V8.6a8 8 0 0 0 4.4 1.4V6.7a4.6 4.6 0 0 1-4.4-4.7z"/></svg>',
  whatsapp: '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M12.04 2a9.9 9.9 0 0 0-8.5 15l-1.3 4.8 4.9-1.3A9.9 9.9 0 1 0 12.04 2zm5.8 14.1c-.2.7-1.4 1.3-2 1.4-.5.1-1.2.1-1.9-.1a17 17 0 0 1-1.7-.6 13.4 13.4 0 0 1-5.1-4.5c-.4-.5-1.3-1.7-1.3-3.3s.8-2.3 1.1-2.6c.3-.3.6-.4.8-.4h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.3.5-.4.5c-.1.1-.3.3-.1.6.2.3.8 1.3 1.6 2.1 1.1 1 2.1 1.3 2.4 1.4.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.6.3.1.2.1.8-.1 1.4z"/></svg>',
};

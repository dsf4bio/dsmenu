import { REMAKE_THEMES } from './themes-remake.js';

// =====================================================================
// Modelli v2: ogni modello è solo grafica (un CSS) sopra il motore comune.
// Codici mdc-101 e seguenti (il database accetta qualsiasi mdc-NNN): è quello salvato nel gestionale come tema del menu.
//   css        file in assets/v2/themes/
//   fonts      caratteri da precaricare (il primo è quello del titolo)
//   color      colore della barra del browser sul telefono
//   index      numerazione delle sezioni: 'num' (01, 02…) o 'none'
//   allergens  'text' (nomi per esteso) o 'icons' (icone con il nome per i lettori di schermo)
//   bg         colore dello sfondo: serve per regolare il colore del locale (info.color) sul contrasto
//   demo       menu di fantasia per le pagine dimostrative (tools/v2-demo/<demo>.json; osteria = tests/fixture-v2-osteria.json)
// =====================================================================

export const V2_THEMES = {
  'mdc-101': {
    bg: '#f2ece1',
    label: 'Carta',
    family: 'trattoria · osteria · ristorante',
    css: 'carta.css',
    fonts: ['/assets/fonts/v2-fraunces-roman.woff2'],
    color: '#f2ece1',
    index: 'num',
    allergens: 'text',
    demo: 'osteria',
  },
  'mdc-102': {
    bg: '#fbf5ea',
    label: 'Fornace',
    family: 'pizzeria',
    css: 'fornace.css',
    fonts: ['/assets/fonts/v2-archivo.woff2'],
    color: '#c9241a',
    index: 'num',
    allergens: 'icons',
    demo: 'pizzeria',
  },
  'mdc-103': {
    bg: '#0e1118',
    label: 'Notturno',
    family: 'cocktail bar · wine bar',
    css: 'notturno.css',
    fonts: ['/assets/fonts/v2-cormorant-roman.woff2', '/assets/fonts/v2-jost.woff2'],
    color: '#0e1118',
    index: 'none',
    allergens: 'text',
    demo: 'cocktail',
  },
  'mdc-104': {
    bg: '#f6f3ec',
    label: 'Washi',
    family: 'sushi · cucina giapponese',
    css: 'washi.css',
    fonts: ['/assets/fonts/v2-zenmincho-400.woff2', '/assets/fonts/v2-jost.woff2'],
    color: '#f6f3ec',
    index: 'num',
    allergens: 'text',
    demo: 'sushi',
  },
  'mdc-105': {
    bg: '#ffd84a',
    label: 'Smash',
    family: 'hamburgeria · street food',
    css: 'smash.css',
    // il colore fa da fondo a prezzi, numeri e pulsanti (con il testo sopra), non da testo
    accentFill: true,
    fonts: ['/assets/fonts/v2-archivoblack.woff2', '/assets/fonts/v2-spacemono-400.woff2'],
    color: '#ffd84a',
    index: 'num',
    allergens: 'icons',
    demo: 'burger',
  },
  'mdc-106': {
    bg: '#f9ece8',
    label: 'Vetrina',
    family: 'bar · pasticceria · caffetteria',
    css: 'vetrina.css',
    fonts: ['/assets/fonts/v2-dmserif-roman.woff2', '/assets/fonts/v2-outfit.woff2'],
    color: '#f9ece8',
    index: 'num',
    allergens: 'icons',
    demo: 'pasticceria',
  },
  // i 21 modelli storici rifatti sul motore v2 (tools/v2-remake/genera.py)
  ...REMAKE_THEMES,
  // 8 modelli storici ridisegnati da capo (tools/v2-nuovi/genera.py): stessi codici, stile tutto nuovo
  'mdc-004': {
    bg: '#f6f5f0',
    label: 'Linea',
    family: 'bar · caffetteria',
    css: 'n-linea.css',
    fonts: ['/assets/fonts/v2-archivo.woff2'],
    color: '#f6f5f0',
    index: 'num',
    allergens: 'icons',
    demo: 'caffe',
  },
  'mdc-014': {
    bg: '#171311',
    label: 'Fuoco & Brace',
    family: 'carne alla brace · steakhouse',
    css: 'n-brace.css',
    fonts: [],
    color: '#171311',
    index: 'num',
    allergens: 'icons',
    demo: 'griglia',
  },
  'mdc-016': {
    bg: '#f4f1ea',
    label: 'Aura',
    family: 'cucina contemporanea',
    css: 'n-aura.css',
    fonts: [],
    color: '#f4f1ea',
    index: 'num',
    allergens: 'text',
    demo: 'contemporaneo',
  },
  'mdc-017': {
    bg: '#fdfaf0',
    label: 'Il Focolare',
    family: 'trattoria di famiglia',
    css: 'n-quaderno.css',
    fonts: [],
    color: '#fdfaf0',
    index: 'none',
    allergens: 'text',
    demo: 'trattoria',
  },
  'mdc-018': {
    bg: '#f2ecdf',
    label: 'Vesuvio',
    family: 'pizza fritta · friggitoria',
    css: 'n-cartolina.css',
    fonts: [],
    color: '#f2ecdf',
    index: 'num',
    allergens: 'icons',
    demo: 'friggitoria',
  },
  'mdc-019': {
    bg: '#fbf3df',
    label: 'La Piadaia',
    family: 'chiosco di piadine in riviera',
    css: 'n-riviera.css',
    fonts: [],
    color: '#fbf3df',
    index: 'num',
    allergens: 'icons',
    demo: 'chiosco',
  },
  'mdc-020': {
    bg: '#f3ead6',
    label: 'Zucchero Velo',
    family: 'caffè storico · pasticceria',
    css: 'n-liberty.css',
    fonts: [],
    color: '#f3ead6',
    index: 'none',
    allergens: 'text',
    demo: 'caffe-storico',
  },
  'mdc-021': {
    bg: '#11252a',
    label: 'The Copper Fox',
    family: 'birrificio artigianale',
    css: 'n-etichetta.css',
    fonts: [],
    color: '#11252a',
    index: 'num',
    allergens: 'icons',
    demo: 'birrificio',
  },
};

export const isV2 = (name) => Object.prototype.hasOwnProperty.call(V2_THEMES, name);

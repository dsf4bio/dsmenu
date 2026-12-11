// =====================================================================
// Modelli v2: ogni modello è solo grafica (un CSS) sopra il motore comune.
// Codici mdc-101 e seguenti (il database accetta qualsiasi mdc-NNN): è quello salvato nel gestionale come tema del menu.
//   css        file in assets/v2/themes/
//   fonts      caratteri da precaricare (il primo è quello del titolo)
//   color      colore della barra del browser sul telefono
//   index      numerazione delle sezioni: 'num' (01, 02…) o 'none'
//   allergens  'text' (nomi per esteso) o 'icons' (icone con il nome per i lettori di schermo)
//   demo       menu di fantasia per le pagine dimostrative (tools/v2-demo/<demo>.json; osteria = tests/fixture-v2-osteria.json)
// =====================================================================

export const V2_THEMES = {
  'mdc-101': {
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
    label: 'Smash',
    family: 'hamburgeria · street food',
    css: 'smash.css',
    fonts: ['/assets/fonts/v2-archivoblack.woff2', '/assets/fonts/v2-spacemono-400.woff2'],
    color: '#ffd84a',
    index: 'num',
    allergens: 'icons',
    demo: 'burger',
  },
  'mdc-106': {
    label: 'Vetrina',
    family: 'bar · pasticceria · caffetteria',
    css: 'vetrina.css',
    fonts: ['/assets/fonts/v2-dmserif-roman.woff2', '/assets/fonts/v2-outfit.woff2'],
    color: '#f9ece8',
    index: 'num',
    allergens: 'icons',
    demo: 'pasticceria',
  },
};

export const isV2 = (name) => Object.prototype.hasOwnProperty.call(V2_THEMES, name);

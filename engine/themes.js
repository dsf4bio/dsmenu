// =====================================================================
// Modelli v2: ogni modello è solo grafica (un CSS) sopra il motore comune.
// Codici mdc-101 e seguenti (il database accetta qualsiasi mdc-NNN): è quello salvato nel gestionale come tema del menu.
//   css        file in assets/v2/themes/
//   fonts      caratteri da precaricare (il primo è quello del titolo)
//   color      colore della barra del browser sul telefono
//   index      numerazione delle sezioni: 'num' (01, 02…) o 'none'
//   allergens  'text' (nomi per esteso) o 'icons' (icone con il nome per i lettori di schermo)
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
  },
};

export const isV2 = (name) => Object.prototype.hasOwnProperty.call(V2_THEMES, name);

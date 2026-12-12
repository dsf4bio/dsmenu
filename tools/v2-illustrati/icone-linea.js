// Copia delle vecchie illustrazioni a tratto (engine/icons-food.js prima dei disegni a colori pieni).
// La usa solo tools/v2-illustrati/genera.py per i loghi d'esempio, che prendono i colori del modello.
// =====================================================================
// Illustrazioni dei piatti e delle bevande (modelli con icons: 'line' o 'ring').
// Disegnate apposta, a tratto, 48×48: contorno = currentColor, riempimenti dalle variabili del modello:
//   .f chiaro (pane, impasto)   .k scuro (carne, nori)   .r rosso (pomodoro, vino)   .y giallo (birra, formaggio)
//   .g verde (foglie, basilico) .w bianco (riso, panna) .d puntini pieni
// Sono decorative (aria-hidden): il nome del piatto è sempre scritto.
// =====================================================================

const I = {
  pizza: '<path class="f" d="M7 41 19.5 8.5C29 11 36 18.5 39.5 28.5z"/><path d="M21 13.5c6.4 2.2 11.4 7.3 14 13.6"/><circle class="r" cx="18.5" cy="26" r="2.6"/><circle class="r" cx="25.5" cy="31" r="2.3"/><circle class="r" cx="14" cy="35" r="2"/><circle class="r" cx="24" cy="21.5" r="1.8"/><path class="g" d="M33 13c2.5-5 7-6.5 10.5-4.5-1.5 4.5-6 6.5-10.5 4.5z"/><path class="g" d="M33 13c-1.6-3.6-.6-6.6 2-8.4"/>',
  'pizza-tonda': '<circle class="f" cx="24" cy="24" r="18"/><circle class="r" cx="24" cy="24" r="13.5"/><path d="M24 10.5v27M12.3 17.2l23.4 13.6M12.3 30.8l23.4-13.6"/><circle class="w" cx="18" cy="21" r="2.2"/><circle class="w" cx="29" cy="20" r="2"/><circle class="w" cx="22" cy="31" r="2.2"/><circle class="w" cx="31" cy="29" r="1.8"/>',
  burger: '<path class="f" d="M8 21.5C8 12.5 15 8 24 8s16 4.5 16 13.5z"/><path class="d" d="M17 13.6h.01M23 11.6h.01M29 13.4h.01M20 16.8h.01M27 17h.01" stroke-width="2.4"/><path class="g" d="M7 25.5c2.2 2.6 4.4 2.6 6.6 0 2.2 2.6 4.4 2.6 6.6 0 2.2 2.6 4.4 2.6 6.6 0 2.2 2.6 4.4 2.6 6.6 0 2.2 2.6 4.4 2.6 6.6 0"/><rect class="y" x="8.5" y="24" width="31" height="3" rx="1"/><rect class="k" x="8" y="28.5" width="32" height="6" rx="3"/><path class="f" d="M8.5 36h31v.5c0 3-2 4.5-5 4.5H13.5c-3 0-5-1.5-5-4.5z"/>',
  patatine: '<rect class="y" x="14" y="9" width="3.4" height="18" rx="1"/><rect class="y" x="18.6" y="6" width="3.4" height="20" rx="1"/><rect class="y" x="23.2" y="8" width="3.4" height="19" rx="1"/><rect class="y" x="27.8" y="5.5" width="3.4" height="21" rx="1"/><rect class="y" x="32.2" y="10" width="3.2" height="16" rx="1"/><path class="r" d="M11 21h26l-3.4 21H14.4z"/><path d="M17 27.5c4.6 2 9.4 2 14 0"/>',
  pasta: '<path class="f" d="M9.5 24c.3-4.5 3.6-7 7-6.4 1.7-3.4 5.6-4.4 8.4-2.2 3-2.6 7.6-1.6 9 2.2 3.2-.4 5.6 2.4 5.5 6.4"/><path d="M14 24c.4-2.8 2.6-4 4.8-3.6M21 24c-.2-3.4 2.6-5.4 5.4-4.6M28 24c.6-2.6 3-3.6 5.2-2.6"/><path class="g" d="M21 13c-3.4-1.4-4.6-4.4-3.4-7.4 3.2.6 4.6 3.6 3.4 7.4z"/><path class="g" d="M24.5 13c1.6-3.4 4.6-4.6 7.6-3.4-.8 3.2-3.8 4.6-7.6 3.4z"/><path class="w" d="M5 24h38c-.4 7.8-6 13-13.4 13.6h-11.2C11 37 5.4 31.8 5 24z"/><path d="M18 37.6V41h12v-3.4"/>',
  spaghetti: '<ellipse class="w" cx="24" cy="34" rx="20" ry="6.5"/><path class="f" d="M9 33c-.6-7 5-13.6 15-13.6S39.6 26 39 33c-4.4 2-9.4 3-15 3s-10.6-1-15-3z"/><path d="M14 31c1-5 5-7.8 10-7.8M18 33c.6-3.8 3.4-6 7-6s6 2.4 6.4 5.6M24 23.2c5 0 8.6 3 9.6 7.4"/><path class="g" d="M22 19.4c-3-2-3.6-5-2-7.6 3 1.2 4 4.2 2 7.6z"/><path class="g" d="M25.6 19.4c2.2-3 5.4-3.6 8-2.2-1.4 3-4.6 3.8-8 2.2z"/>',
  risotto: '<ellipse class="w" cx="24" cy="33" rx="20" ry="7"/><path class="y" d="M8.5 31.5C9 24.5 15.4 20 24 20s15 4.5 15.5 11.5c-4.4 2.2-9.6 3.3-15.5 3.3s-11.1-1.1-15.5-3.3z"/><path class="d" d="M15 28h.01M19 25.4h.01M24 27h.01M29 24.8h.01M33 28.4h.01M21 30.6h.01M27.4 30.4h.01" stroke-width="2.6"/><path class="g" d="M24 20c-3-1.6-4-4.4-2.8-7.2 3 .8 4 3.6 2.8 7.2z"/><path class="g" d="M24 20c1.8-3 4.8-4 7.4-2.6-1 3-4 4-7.4 2.6z"/>',
  insalata: '<path class="g" d="M10 22c-1.6-5 1-9 5-9.6 1-4.4 6-6 9-3 3.6-2.4 8.4-.6 9 3.8 4 .8 6 5 4 8.8"/><path class="g" d="M15 21c1-4 4-6 7.4-5.4M26 20c.6-3.4 3.4-5.6 7-5"/><circle class="r" cx="20" cy="18" r="3.4"/><circle class="r" cx="30" cy="17.6" r="3"/><path class="w" d="M5 22h38c-.6 9-7.6 15.6-16 15.6h-6C12.6 37.6 5.6 31 5 22z"/><path d="M17 37v3.6h14V37"/>',
  bistecca: '<path class="k" d="M6 23.4C6 13.6 14.4 7 25 7c9.6 0 17 5.6 17 13.6 0 6-3.4 9-7.4 11.8-3.2 2.2-4.2 6.4-8.6 8.4-3.4 1.6-7.6 1.6-11 0C9.6 38.2 6 31.8 6 23.4z"/><path class="r" d="M10 23.4c0-7.6 6.6-12.6 15-12.6 7.6 0 13 4 13 10 0 4.4-2.6 6.8-5.8 9.2-2.8 2.2-3.8 5.4-7.2 6.8-2.4 1-5.4 1-7.8 0-4.4-2-7.2-6.6-7.2-13.4z"/><path class="w" d="M22.4 12.4h3.6v10.2l9.6-1.8.6 3.6-10.2 1.8v11.2h-3.6z"/><path d="M13.6 17.4c2.6-2.6 6-4.2 10-4.6" stroke-width="1.4"/><path d="M13.8 30.4l3.6-3.6M16.4 33.6l3.6-3.6M30.4 18.4l3.6-3.6" stroke-width="1.4"/>',
  pollo: '<path class="k" d="M11 37.5c-6-5-6-14.4 0-20 6.4-6 15.6-6 19.6 0 3.4 5 1.8 11-3.6 14.6-5.6 3.8-10.6 9-16 5.4z"/><path class="w" d="M28.4 22.4 36 14.8"/><path class="w" d="M35.4 15.4c-1.6-1.6-1.6-4 0-5.2 1.4-1 3.2-.6 3.8.8 1.4-.4 2.8.6 2.8 2.2 0 1.8-1.8 3-3.6 2.4-.8 1.4-2.6 1.4-3-.2z"/><path d="M13 30c-1.4-2.6-1.2-6 .6-8.6"/>',
  pesce: '<path class="w" d="M5 24c5.4-7.4 11.6-10.4 18.4-10.4 6.4 0 11 3 14 7.4L43.5 15c-1.4 6-1.4 12 0 18L37.4 27c-3 4.4-7.6 7.4-14 7.4C16.6 34.4 10.4 31.4 5 24z"/><circle class="d" cx="13" cy="22" r="1.6"/><path d="M19 17.4c1.8 4 1.8 9.2 0 13.2"/><path d="M5 24c2.6.6 5 .6 7.4 0"/>',
  gamberi: '<path class="r" d="M36.6 11.6c-9.6-4-21-.4-24.6 9-2.8 7.4 1.6 14 8.4 15.8l1.6-5.4c-4.4-1.4-6.6-5.4-4.8-9.8 2.4-6 10.4-7.6 17-4.8z"/><path d="M17.6 18.4l4.4 3.6M15 23.6h5.4M15.4 29l5-1.6"/><path class="r" d="M20.4 36.4l-4.8 5.2 7.6-.6-1.2-5.2"/><path d="M36.6 11.6 42 7.4M35.4 15.4l6.6-1.6"/><circle class="d" cx="32" cy="12.6" r="1.4"/>',
  kebab: '<path d="M24 3v42"/><path class="k" d="M15 9h18l-2.4 26H17.4z"/><path class="f" d="M15.6 14.4 32.4 12M16 20.4l16-3.2M16.6 26.4l15-3.4M17 31.6l14-3.2"/><path d="M18 40h12"/>',
  spiedino: '<path d="M5 43 43 5"/><rect class="k" x="10" y="27" width="11" height="11" rx="3" transform="rotate(-45 15.5 32.5)"/><rect class="g" x="18.5" y="18.5" width="11" height="11" rx="3" transform="rotate(-45 24 24)"/><rect class="k" x="27" y="10" width="11" height="11" rx="3" transform="rotate(-45 32.5 15.5)"/>',
  wrap: '<g transform="rotate(-45 24 24)"><rect class="f" x="3" y="16.5" width="36" height="15" rx="7.5"/><path d="M12 16.5c2.4 4.6 2.4 10.4 0 15M20 16.5c2.4 4.6 2.4 10.4 0 15"/><path class="g" d="M36 17c4-2 8 .6 8 4 2.4 1.6 2.4 4.4 0 6 0 3.4-4 6-8 4"/></g><circle class="r" cx="35" cy="13.4" r="2.6"/>',
  piadina: '<path class="f" d="M5 31C8 17 19.4 9.6 31.4 9.6c7 0 11.6 3.4 11.6 7.4C40 28 26.4 35.6 5 31z"/><path class="g" d="M8.6 31.4c6-1.4 10.6-.8 14.6-2.4 4.6-1.8 8.6-5.4 13-6.4 2.4-.6 4.6-2 6.2-4"/><path class="d" d="M19 20h.01M25.6 16.4h.01M31.4 14.4h.01M22 24.4h.01M14.6 25h.01" stroke-width="2.6"/>',
  maki: '<path class="k" d="M6 24v10c0 2.2 3.6 4 8 4s8-1.8 8-4V24"/><ellipse class="w" cx="14" cy="24" rx="8" ry="4"/><ellipse class="r" cx="14" cy="24" rx="3.6" ry="1.8"/><path class="k" d="M26 17v10c0 2.2 3.6 4 8 4s8-1.8 8-4V17"/><ellipse class="w" cx="34" cy="17" rx="8" ry="4"/><ellipse class="r" cx="34" cy="17" rx="3.6" ry="1.8"/>',
  nigiri: '<path class="w" d="M6 30c0-4 4-6.4 9-6.4h18c5 0 9 2.4 9 6.4s-4 6.4-9 6.4H15c-5 0-9-2.4-9-6.4z"/><path class="r" d="M5 24.4C7 18.6 14 15.6 24 15.6s17 3 19 8.8c-4 1.8-11 2.6-19 2.6s-15-.8-19-2.6z"/><path d="M15 19l3 6M22 17.4l2.6 8.6M29.4 17.8l1.4 8"/><path class="k" d="M21 26.6h6v9.8h-6z"/>',
  ramen: '<path d="M27 4 41 18M32 3.4l12 12"/><path class="y" d="M6.6 21.4c3.4-1.6 7-1.6 10.4 0s7 1.6 10.4 0 7-1.6 10.4 0 4.2.8 4.2.8"/><path class="w" d="M4 22h40c-.4 8.6-7.6 15.4-16.4 15.4h-7.2C11.6 37.4 4.4 30.6 4 22z"/><path d="M17 37.4v3.6h14v-3.6"/><path class="r" d="M12 27.6h8"/>',
  zuppa: '<path d="M16 6c-2 2.4 2 4.2 0 6.6M24 4.4c-2 2.4 2 4.2 0 6.6M32 6c-2 2.4 2 4.2 0 6.6"/><path class="r" d="M4 19h40c-.4 9.4-7.6 17-16.4 17h-7.2C11.6 36 4.4 28.4 4 19z"/><path class="w" d="M4.6 19h38.8"/><path d="M16 36v4h16v-4"/>',
  panino: '<path class="f" d="M5 22c0-6.6 8.6-11 19-11s19 4.4 19 11z"/><path d="M14 17.4l3-3.6M22 16.6l3-3.6M30 17.4l3-3.6"/><path class="g" d="M4 25c2.6 2.4 5.2 2.4 7.8 0 2.6 2.4 5.2 2.4 7.8 0 2.6 2.4 5.2 2.4 7.8 0 2.6 2.4 5.2 2.4 7.8 0 2.6 2.4 5.2 2.4 8.8 0"/><rect class="r" x="6" y="27" width="36" height="4" rx="2"/><path class="f" d="M5 33h38v.6c0 3.6-3 5.4-7 5.4H12c-4 0-7-1.8-7-5.4z"/>',
  hotdog: '<path class="f" d="M6 28c0 6.6 5.4 10 11 10h14c5.6 0 11-3.4 11-10z"/><rect class="k" x="3" y="20" width="42" height="9" rx="4.5"/><path class="y" d="M8 24.6c2-2 4-2 6 0s4 2 6 0 4-2 6 0 4 2 6 0 4-2 6 0" fill="none"/><path class="f" d="M7 21c0-3.6 3.6-6 9-6h16c5.4 0 9 2.4 9 6z"/>',
  fritti: '<path class="y" d="M8 26c-2.6-4 0-9.6 5-9.6 2-3.4 7.6-3 9.4.6 3.4.6 4.6 5 2.4 7.6 1 4-3 7.2-7 5.6-3.6 2.4-9 0-9.8-4.2z"/><path class="y" d="M24 34c-1.4-4.6 2.4-8.4 6.6-7.4 2.4-3.2 8-2.4 9.2 1.6 3.4 1.4 3.4 6.4 0 7.8-1.2 4.4-7.2 5.4-9.6 2-3.4.6-6-1.4-6.2-4z"/><path class="y" d="M26 16c-1-3.6 2.4-6.6 6-5.6 2.6-2 6.6-.6 7.2 2.6 2.6 1.6 2.2 5.8-.8 6.6-1.4 3-6 3.2-7.6.4-2.6 0-4.6-1.6-4.8-4z"/>',
  gelato: '<path class="f" d="M14.6 24 24 44l9.4-20z"/><path d="M17.4 30l10.4 5.6M15.6 26.4l14.2 7.4M30.6 30l-10.4 5.6M32.4 26.4l-14.2 7.4"/><path class="y" d="M12.6 24.6c-2.8-1.6-3-6 .2-7.6-.2-5.6 4.6-10 11.2-10s11.4 4.4 11.2 10c3.2 1.6 3 6 .2 7.6z"/>',
  coppetta: '<circle class="r" cx="17" cy="20" r="6.4"/><circle class="y" cx="31" cy="20" r="6.4"/><circle class="w" cx="24" cy="13.6" r="6.4"/><path class="f" d="M8 24h32l-4 17H12z"/><path d="M10 29h28"/>',
  torta: '<path class="f" d="M6 24 31 13l11 6v17L6 39z"/><path class="w" d="M6 24 31 13l11 6L6 24z"/><path d="M6 31.4l36-4.4"/><path class="r" d="M42 19v17"/><circle class="r" cx="28" cy="15" r="3"/><path d="M28.6 12c.6-2.6 2.4-4.6 5-5.6"/>',
  cupcake: '<path class="f" d="M11 27h26l-3.4 15H14.4z"/><path d="M18 27.6 19.6 42M24 27.6V42M30 27.6 28.4 42"/><path class="w" d="M9.6 27.4c-2.6-.6-3.2-4.6-.6-6 0-3.6 3.2-5.8 6.4-5 .6-3.6 4.4-5.4 7.8-4.4 2.2-1.6 6.6-.6 7.4 2.6 3.4-.4 6.4 2.4 5.6 6 2.4 1.6 2 5.6-.8 6.8z"/><circle class="r" cx="24" cy="9" r="3"/><path d="M24.6 6c.6-1.8 1.8-3 3.6-3.4"/>',
  cornetto: '<path class="f" d="M5 33c1.6-12 10-20 19-20s17.4 8 19 20c-3 1.8-6 1-7.6-1.4-3.6 3.6-19.2 3.6-22.8 0C11 34 8 34.8 5 33z"/><path d="M15 16.4l3.4 15.4M24 13v19.4M33 16.4l-3.4 15.4M9.4 22.6l3.8 9.2M38.6 22.6l-3.8 9.2"/>',
  ciambella: '<circle class="f" cx="24" cy="24" r="17"/><path class="r" d="M9.4 21c1-6.6 7-11.4 14.6-11.4S37.6 14.4 38.6 21c-1.6 2.4-3.4.4-5 2.4s-3.6-.6-5.6 1.4-3.2-.4-4 .2c-2 1.6-3.6-.6-5.4.4-1.8 1.2-3.2-1.4-4.8-.6-1.8.8-3.2-1-4.4-3.8z"/><circle class="w" cx="24" cy="24" r="5.4"/><path class="d" d="M16 16.4h.01M30.6 15.6h.01M21.6 13h.01M33.6 20h.01" stroke-width="2.4"/>',
  biscotti: '<circle class="f" cx="18" cy="28" r="12"/><path class="d" d="M13 24h.01M20 22h.01M23 29.6h.01M15 32.6h.01M19 27.6h.01" stroke-width="3"/><circle class="k" cx="33" cy="16" r="9"/><path class="w" d="M27 13.4c2-1.4 4-1.4 6 0s4 1.4 6 0" fill="none"/>',
  coppa: '<path class="w" d="M10 6h28l-2.4 20c-.6 5.4-5 9-11.6 9s-11-3.6-11.6-9z"/><path class="k" d="M10.8 12.4h26.4l-.6 5H11.4z"/><path class="f" d="M11.6 19.6h24.8l-.6 5H12.2z"/><path d="M24 35v6M16 42h16"/>',
  caffe: '<path d="M20 7c-1.6 2 1.6 3.6 0 5.6M26 6c-1.6 2 1.6 3.6 0 5.6"/><path class="w" d="M5 37c0-1.8 8.2-3.4 19-3.4S43 35.2 43 37c0 2.4-8.2 4.2-19 4.2S5 39.4 5 37z"/><path d="M33.6 21.6h2.6c2.2 0 4 1.8 4 4s-1.8 4-4 4h-3.6"/><path class="w" d="M12 18h22v6.4c0 6-4.8 10.8-10.8 10.8h-.4C16.8 35.2 12 30.4 12 24.4z"/><ellipse class="w" cx="23" cy="18" rx="11" ry="3"/><ellipse class="k" cx="23" cy="18" rx="8.6" ry="1.9"/><path d="M16.4 23.4c.4 3 1.6 5.4 3.4 7" stroke-width="1.6"/>',
  te: '<path d="M30 6v12"/><rect class="y" x="26.6" y="4" width="7" height="6" rx="1"/><path class="w" d="M8 18h28v8c0 6.6-5.6 11-14 11S8 32.6 8 26z"/><path d="M36 20h2.4c2.6 0 4.6 2 4.6 4.4s-2 4.4-4.6 4.4H35"/><path class="f" d="M4 39c0 2 4 3.4 18 3.4S40 41 40 39"/>',
  vino: '<path class="w" d="M15 43c0-1.7 4-3 9-3s9 1.3 9 3z"/><path d="M24 29v11"/><path class="w" d="M13.4 5h21.2c1.2 8.4.6 14.4-2.4 18.6C30 26.8 27.4 28.6 24 28.6s-6-1.8-8.2-5C12.8 19.4 12.2 13.4 13.4 5z"/><path class="r" d="M13 14h22c-.3 3.8-1.2 7-2.8 9.6C30 26.8 27.4 28.6 24 28.6s-6-1.8-8.2-5C14.2 21 13.3 17.8 13 14z"/><path d="M17.4 8.6c-.4 1.8-.5 3.4-.3 5" stroke-width="1.6"/>',
  bollicine: '<path class="y" d="M18.6 4h10.8c.8 11-.4 20-5.4 21-5-1-6.2-10-5.4-21z"/><path d="M24 25v16M17 42h14"/><path class="d" d="M22 11h.01M25.6 15h.01M23 19h.01M26 8.6h.01" stroke-width="2"/>',
  birra: '<path class="y" d="M9 14h22v24c0 2.2-1.8 4-4 4H13c-2.2 0-4-1.8-4-4z"/><path d="M31 18h4.4c2.6 0 4.6 2 4.6 4.6v6.8c0 2.6-2 4.6-4.6 4.6H31"/><path d="M15 21v15M20 21v15M25 21v15"/><path class="w" d="M7.6 15.6c-2.6-1-2.6-5 .4-5.6.6-3.6 4.6-5.4 7.6-3.6 1.6-2.4 5.6-2.4 7.2 0 3-1.6 7 0 7 3.6 2.6.6 3 4.4.4 5.6z"/>',
  pinta: '<path class="y" d="M11 12h26l-3 30H14z"/><path class="w" d="M10 13.4c-2.2-1-2-4.6.6-5.2.8-3 4.4-4.4 7-2.6 1.8-2 5.4-2 7 .2 2.4-1.8 6.4-.6 6.8 2.4 2.6.4 3.8 2.6 2.8 4.6-.4.8-1.2 1.2-2 1.4z"/><path d="M14 24h20"/><path class="d" d="M20 30h.01M26 34h.01M22.4 37h.01" stroke-width="2"/>',
  luppolo: '<path class="g" d="M24 10c-6 2.4-9 8-9 14.4C15 33 19 40 24 42c5-2 9-9 9-17.6 0-6.4-3-12-9-14.4z"/><path d="M17.4 18.4c4.4 2 8.8 2 13.2 0M15.6 25.6c5.4 2.4 11.4 2.4 16.8 0M17 33c4.6 2 9.4 2 14 0"/><path d="M24 10c0-3 1.6-5.6 4.6-6.6"/>',
  cocktail: '<path class="w" d="M6 9h36L24 27z"/><path class="r" d="M10.6 13.6h26.8L24 27z"/><path d="M24 27v13M16 41h16"/><path d="M30 4l-6 13"/><circle class="g" cx="22.6" cy="19.4" r="2.4"/><path d="M33 4.4 38 4"/>',
  spritz: '<path class="r" d="M13 16h22v20c0 3.4-2.6 6-6 6h-10c-3.4 0-6-2.6-6-6z"/><path class="w" d="M13 16h22v5H13z"/><circle class="y" cx="31" cy="15" r="5.4"/><path d="M31 9.6v10.8M25.6 15h10.8"/><path d="M20 4l3 24"/>',
  bibita: '<path class="r" d="M12 15h24l-3 27H15z"/><path class="w" d="M10 11h28v4H10z"/><path d="M27 11 29.6 3H36"/><path d="M14 22h20"/>',
  acqua: '<rect class="k" x="19.4" y="3" width="9.2" height="4.6" rx="1.2"/><path class="w" d="M20.2 7.6h7.6v3c0 1.6 1 2.8 2.6 4.2 2.4 2 3.6 4.4 3.6 7.6V40c0 2.2-1.8 4-4 4H18c-2.2 0-4-1.8-4-4V22.4c0-3.2 1.2-5.6 3.6-7.6 1.6-1.4 2.6-2.6 2.6-4.2z"/><path d="M14.4 21c3.2 1.6 6.4 1.6 9.6 0s6.4-1.6 9.6 0" stroke-width="1.6"/><path class="g" d="M14 27h20v9H14z"/><path d="M19 31.4h10" stroke-width="1.6"/><path d="M17.6 16.6c-1 1-1.6 2.2-1.8 3.6" stroke-width="1.6"/><circle cx="28.6" cy="40" r="1" stroke-width="1.2"/><circle cx="20" cy="39.4" r=".8" stroke-width="1.2"/>',
  formaggi: '<path class="y" d="M4 30 30 12l14 6v16L4 38z"/><path d="M4 30h40"/><circle class="w" cx="14" cy="34" r="2"/><circle class="w" cx="26" cy="33.6" r="2.6"/><circle class="w" cx="37" cy="23.6" r="2"/><circle class="w" cx="35.6" cy="33.6" r="1.6"/>',
  pane: '<path class="f" d="M5 30c0-9 8.6-16 19-16s19 7 19 16c0 3.4-2 5.4-5 5.4H10c-3 0-5-2-5-5.4z"/><path d="M14 22l4 5M22 19.6l4 5M30 19.6l4 5"/>',
  uovo: '<ellipse class="w" cx="24" cy="26" rx="19" ry="14"/><circle class="y" cx="22" cy="24" r="6.4"/><path d="M19 21.6c1-1.2 2.4-1.8 3.8-1.6"/>',
  cloche: '<path class="w" d="M34 12c.8 2 2.4 3.4 4.2 4.8 2.6 2 4 4.4 4 7.4 0 4.4-3.6 7.4-8.2 7.4s-8.2-3-8.2-7.4c0-3 1.4-5.4 4-7.4 1.8-1.4 3.4-2.8 4.2-4.8z"/><path d="M34 17.6c-1.6 2-2.4 4.4-2.4 7.2M34 17.6c1.6 2 2.4 4.4 2.4 7.2M34 12V8.6" stroke-width="1.5"/><circle class="r" cx="17" cy="29" r="11"/><path class="g" d="M17 18.6c-1.8-1.6-4.4-1.8-6.2-.6 1.6.4 2.6 1.2 3.2 2.4-1.8.2-3.2 1-4 2.4 2.4.4 4.8 0 6.8-1.6 2 1.6 4.4 2 6.8 1.6-.8-1.4-2.2-2.2-4-2.4.6-1.2 1.6-2 3.2-2.4-1.8-1.2-4.4-1-6.2.6z"/><path d="M10.4 27.4c.4-2.2 1.6-4 3.4-5.2" stroke-width="1.6"/><path class="g" d="M27.6 41c2.2-4.4 6.6-6.6 11.6-5.8-1.6 4.6-6.2 7-11.6 5.8z"/><path d="M27.6 41c3.2-1.8 6.6-3.4 10-4.4" stroke-width="1.4"/>',
  // cucina italiana, francese, giapponese e irlandese (dicembre 2026)
  lasagna: '<path class="f" d="M6 19.6l19 6.8V42L6 35.2z"/><path class="f" d="M25 26.4 42 18.6v16L25 42z"/><path class="r" d="M6 23.4l19 6.8v3.6L6 27z"/><path class="w" d="M6 27l19 6.8v2.4L6 29.4z"/><path class="r" d="M25 30.2l17-7.8v3.6l-17 7.8z"/><path class="w" d="M25 33.8 42 26v2.4l-17 7.8z"/><path class="r" d="M6 32.2l19 6.8v1.4L6 33.6zM25 39l17-7.8v1.4L25 40.4z"/><path class="y" d="M6 19.6 23 11.8l19 6.8-17 7.8z"/><path class="d" d="M15 19h.01M21 16.4h.01M27 18.6h.01M23 21.6h.01M32 19.6h.01M18 22.4h.01" stroke-width="2.2"/><path class="g" d="M27 13c-1.2-3 .4-5.8 3.4-6.8 1.2 3-.4 5.8-3.4 6.8z"/>',
  ravioli: '<rect class="f" x="4.6" y="8.6" width="20" height="20" rx="2.4" transform="rotate(-10 14.6 18.6)"/><path d="M8.6 13.4l12.4-2.2 2.2 12.4-12.4 2.2z" stroke-dasharray="1.4 2.4" stroke-width="1.6"/><path d="M12.4 19.6c-.4-2 .8-3.8 2.8-4.2"/><rect class="f" x="20" y="21" width="20" height="20" rx="2.4" transform="rotate(12 30 31)"/><path d="M25.2 24.6l12.2 2.6-2.6 12.2-12.2-2.6z" stroke-dasharray="1.4 2.4" stroke-width="1.6"/><path d="M27.4 31.4c.4-2 2.2-3.2 4.2-2.8"/><path class="g" d="M31 13c3-5 8-6.4 12-5-1.6 4.6-6.6 7-12 5z"/><path d="M31 13c3-1.6 6-3.2 9-3.6"/>',
  gnocchi: '<ellipse class="f" cx="14" cy="20.6" rx="5.4" ry="3.8" transform="rotate(-18 14 20.6)"/><path d="M11.6 18.6l.8 3.4M14.4 17.8l.8 3.6M17 17.6l.6 3" stroke-width="1.6"/><ellipse class="f" cx="34" cy="20.6" rx="5.4" ry="3.8" transform="rotate(18 34 20.6)"/><path d="M31 17.6l-.6 3M33.6 17.8l-.8 3.6M36.4 18.6l-.8 3.4" stroke-width="1.6"/><ellipse class="f" cx="24" cy="17.4" rx="5.6" ry="4"/><path d="M21.4 15.2v4.4M24 14.4v6M26.6 15.2v4.4" stroke-width="1.6"/><path class="g" d="M24 12c-2.4-2-2.8-4.8-1.2-7.2 2.6 1.4 3.2 4.2 1.2 7.2z"/><path class="w" d="M5 24h38c-.4 7.8-6 13-13.4 13.6h-11.2C11 37 5.4 31.8 5 24z"/><path d="M18 37.6V41h12v-3.4"/>',
  tiramisu: '<path class="w" d="M8 18l18 6.4V40L8 33.6z"/><path class="w" d="M26 24.4 40 17v16l-14 7z"/><path class="f" d="M8 22.4l18 6.4v4.4L8 26.8z"/><path class="f" d="M26 28.8l14-7.4v4.4l-14 7.4z"/><path class="k" d="M8 18 22 11l18 6-14 7.4z"/><path class="g" d="M23 12c-1.2-3 .4-5.6 3.4-6.6 1.2 3-.4 5.6-3.4 6.6z"/>',
  cannolo: '<g transform="rotate(-32 24 24)"><rect class="f" x="10" y="16.4" width="28" height="15.2" rx="3"/><path d="M16.4 17l-2.6 14M23 16.4 20.4 31.6M29.6 16.4 27 31.6M36 17l-2.4 14"/><ellipse class="w" cx="8.6" cy="24" rx="4" ry="7.6"/><ellipse class="w" cx="39.4" cy="24" rx="4" ry="7.6"/><path class="d" d="M7 21h.01M9.4 26.6h.01M41 21.4h.01M38.4 27h.01" stroke-width="2.4"/></g>',
  bruschetta: '<path class="f" d="M5 30c0-6 5-11 13-12.6 7-1.4 15-1.4 21 1.6 4 2 5 6 3 9.4-1.6 2.8-5 4.6-9 5.2-8 1.2-17 1.4-23-.4C6.6 32.6 5 31.6 5 30z"/><path d="M9.8 29.4c.4-4.4 4.4-7.4 10-8.4 5.4-1 11.4-.8 15.8 1.2"/><rect class="r" x="13" y="21.4" width="5.4" height="5.4" rx="1" transform="rotate(-12 15.7 24.1)"/><rect class="r" x="20.6" y="19" width="5.4" height="5.4" rx="1" transform="rotate(10 23.3 21.7)"/><rect class="r" x="28.4" y="21.4" width="5.4" height="5.4" rx="1" transform="rotate(-8 31.1 24.1)"/><rect class="r" x="19.6" y="26.2" width="5.4" height="5.4" rx="1" transform="rotate(14 22.3 28.9)"/><path class="g" d="M27 17c-1.2-3.6.8-6.6 4.4-7.4.8 3.4-1.2 6.4-4.4 7.4z"/>',
  arancino: '<path class="y" d="M24 5.6c3 0 5 3 7 8 3 6.4 6 11 6 17 0 7-6 11-13 11s-13-4-13-11c0-6 3-10.6 6-17 2-5 4-8 7-8z"/><path class="d" d="M19.4 26h.01M24.4 22h.01M29 27.4h.01M21.4 33h.01M28 34.4h.01M24 15h.01M16.6 31.4h.01M31.6 32h.01M24.4 29.6h.01M27.6 19h.01M20.6 19.6h.01" stroke-width="2.2"/><path d="M15.6 25.4c.8-2.8 1.8-5 3.2-7.4"/>',
  salumi: '<g transform="rotate(-24 20 18)"><rect class="r" x="5" y="11" width="28" height="13" rx="6.5"/><path d="M11 11.6v12M27 11.6v12" stroke-width="1.4"/></g><path d="M34.6 9.6c1.4-.6 2.6-.4 3.4.6"/><circle class="r" cx="33" cy="30" r="8"/><circle class="w" cx="30.4" cy="28" r="1.2" stroke-width="1"/><circle class="w" cx="35.4" cy="27.4" r="1" stroke-width="1"/><circle class="w" cx="34" cy="32.6" r="1.3" stroke-width="1"/><circle class="w" cx="29.8" cy="32.4" r=".9" stroke-width="1"/><circle class="w" cx="37" cy="31" r=".9" stroke-width="1"/><path class="r" d="M5 38c4-3.4 8.6 1 13-1.8 2 3.2 1.2 6.4-1.6 8-4.4 2.2-8.6-1.6-13 .6-1.4-2.6-.6-5.2 1.6-6.8z"/><path d="M6.4 41.2c3.6-1.2 7.6.8 10.8-.6" stroke-width="1.4"/>',
  mozzarella: '<circle class="w" cx="19" cy="25" r="13"/><path d="M11.6 21c1.4-3 4.2-5 7.4-5.4"/><circle class="r" cx="33" cy="31.4" r="9"/><path d="M33 25.4v12M27.8 28.4l10.4 6M27.8 34.4l10.4-6" stroke-width="1.6"/><path class="g" d="M30 15.6c1-4.6 5-7.4 10-7-.6 4.6-4.8 7.4-10 7z"/><path d="M30 15.6c2.6-2.4 5.6-4.4 8.6-5.6"/>',
  baguette: '<g transform="rotate(-35 24 24)"><rect class="f" x="1" y="18" width="46" height="12" rx="6"/><path d="M9.4 20.4l4.4 7.2M17.4 20.4l4.4 7.2M25.4 20.4l4.4 7.2M33.4 20.4l4.4 7.2"/></g>',
  crepe: '<path class="f" d="M6 38 11 9c12 .6 23 8.4 29 21.4C30 39 17 40 6 38z"/><path d="M11 9l5.4 29.6"/><path d="M14.2 15.6c7.6 1.6 14.8 6.6 19 13.8"/><path class="d" d="M21.6 21.4h.01M26.4 26.4h.01M21 29.6h.01M31 31h.01M17.6 25.6h.01M25 34h.01" stroke-width="1.9"/><path class="r" d="M37 6.6c-3.6 0-5.4 2.8-4.2 5.8.8 2.6 3.2 4.8 4.2 5.8 1-1 3.4-3.2 4.2-5.8 1.2-3-.6-5.8-4.2-5.8z"/><path class="g" d="M34.4 6.4c1.6.6 3.6.6 5.2 0-.6-1.8-1.6-2.6-2.6-2.8-1 .2-2 1-2.6 2.8z"/><path class="d" d="M35.6 10.2h.01M38.4 10.2h.01M37 13h.01" stroke-width="1.6"/>',
  quiche: '<path class="f" d="M4 23c0-5 9-9 20-9s20 4 20 9v6c0 5-9 9-20 9S4 34 4 29z"/><ellipse class="y" cx="24" cy="23" rx="16" ry="6"/><path d="M8.6 30.6v3.4M14 32.6v3.6M19.2 33.8v3.6M24.6 34v3.6M30 33.6v3.6M35.2 32.4v3.4M39.6 30.4v3" stroke-width="1.6"/><path class="d" d="M18 22h.01M24 20.4h.01M30 22.6h.01M21 25.4h.01M27.4 25.6h.01" stroke-width="2.2"/><path class="g" d="M14 22.6c1-1.4 2.4-1.6 3.4-.6M31.6 25c1-1.2 2.4-1.4 3.4-.4"/>',
  escargot: '<path class="g" d="M31 33c3.4-1.6 8.4-.6 10.4 2.6 1.6 2.8-.6 5.4-4.4 5.4H30c-1.6 0-2.4-1.6-1.6-2.8z"/><circle class="f" cx="22" cy="24" r="15"/><path d="M22 24a1.5 1.5 0 0 1 3 0 3 3 0 0 1-6 0 4.5 4.5 0 0 1 9 0 6 6 0 0 1-12 0 7.5 7.5 0 0 1 15 0 9 9 0 0 1-18 0 10.5 10.5 0 0 1 21 0"/><path d="M4 43h40"/>',
  macaron: '<path class="g" d="M20 17c0-3.4 4-5.4 10-5.4s10 2 10 5.4z"/><rect class="w" x="20.6" y="17" width="18.8" height="3.2" rx="1.6"/><path class="g" d="M20 20.2h20c0 3-4 5-10 5s-10-2-10-5z"/><path class="r" d="M7 30c0-3.6 4.4-5.8 11-5.8s11 2.2 11 5.8z"/><rect class="w" x="7.6" y="30" width="20.8" height="3.4" rx="1.7"/><path class="r" d="M7 33.4h22c0 3.2-4.4 5.4-11 5.4s-11-2.2-11-5.4z"/><path d="M8.4 29.6h19.2M21.4 16.6h17.2" stroke-dasharray="1 1.8" stroke-width="1.4"/>',
  'creme-brulee': '<path class="w" d="M5 22v11c0 3.6 8.4 6.6 19 6.6s19-3 19-6.6V22"/><path d="M10 26.6v9.4M16.6 28v10.4M24 28.4v10.8M31.4 28v10.4M38 26.6v9.4" stroke-width="1.6"/><ellipse class="w" cx="24" cy="22" rx="19" ry="6.4"/><ellipse class="y" cx="24" cy="22" rx="15.4" ry="4.8"/><path d="M16.6 20.4l3.6 1.8-1.6 2.6M20.2 22.2l4.6-.8M28 19.6l2 2.6" stroke-width="1.6"/><path class="g" d="M30 12.6c-1-2.8.4-5.4 3.2-6.2 1 2.8-.4 5.4-3.2 6.2z"/><path class="r" d="M24 16.4c-2.2 0-3.4 1.6-2.6 3.6.6 1.4 1.8 2.6 2.6 3.2.8-.6 2-1.8 2.6-3.2.8-2-.4-3.6-2.6-3.6z"/>',
  eclair: '<g transform="rotate(-22 24 24)"><rect class="f" x="3" y="19" width="42" height="13.4" rx="6.7"/><path class="k" d="M5 23.4c0-2.6 2.4-4.4 6.4-4.4h25.2c4 0 6.4 1.8 6.4 4.4 0 1.6-1.6 2.4-3.4 1.6-1.6 1.6-3.6 1.6-5 0-1.6 1.4-3.6 1.4-5 0-1.6 1.4-3.6 1.4-5 0-1.6 1.4-3.6 1.4-5 0-1.6 1.4-3.6 1.4-5 0C6.6 26 5 25.2 5 23.4z"/><path d="M10 29h28" stroke-dasharray="2 3" stroke-width="1.4"/></g>',
  croque: '<path class="f" d="M8 40V21c-2.6-1.2-4-3.4-4-6 0-4.6 4.4-8 10.4-8h19.2C39.6 7 44 10.4 44 15c0 2.6-1.4 4.8-4 6v19z"/><path class="r" d="M8 29h32v4H8z"/><path class="y" d="M5 14c1-4 4.6-6.4 9.4-6.4h19.2c4.8 0 8.4 2.4 9.4 6.4-.4 2-2 2.6-3.4 1.6v3.8c0 1.8-3 1.8-3 0v-2.6c-1.6 1-3.6 1-5 0v5.6c0 1.8-3 1.8-3 0v-5c-1.6 1-3.6 1-5 0v2.4c0 1.8-3 1.8-3 0v-2.4c-1.6.8-3.4.6-4.6-.6v1.4c0 1.8-3 1.8-3 0v-2.2C6.6 16.6 5.4 15.6 5 14z"/><path d="M14 36h20" stroke-width="1.6"/>',
  cozze: '<path class="k" d="M23 41C15.4 39.6 6.4 31 5.4 18.6 4.8 11.4 8.4 6.6 13.4 7.4c6.4 1 10.4 13.4 9.6 33.6z"/><path class="w" d="M21 36.4c-5.2-2.4-11.2-9-12-17.8-.4-4.4 1.4-7.4 4-7 4.2.6 8 10.2 8 24.8z"/><path class="k" d="M25 41c7.6-1.4 16.6-10 17.6-22.4.6-7.2-3-12-8-11.2-6.4 1-10.4 13.4-9.6 33.6z"/><path class="y" d="M27 36.4c5.2-2.4 11.2-9 12-17.8.4-4.4-1.4-7.4-4-7-4.2.6-8 10.2-8 24.8z"/><path d="M29.4 31c2.4-2.4 4.8-6.4 5.8-10.4M31.6 33.2c1.6-1 3-2.6 4.2-4.4" stroke-width="1.4"/><path d="M23 41.4h2"/>',
  cocotte: '<path class="r" d="M41.4 10.6c1.6 1.6 1.4 4.2-.4 6L25.4 33c-1.8 1.8-4.6-.2-3.4-2.4l10.6-19.2c1.6-2.6 7-2.6 8.8-.8z"/><path d="M33 15.4l2.8 2.4M29.4 21.4l2.8 2.2M26 27.4l2.6 2" stroke-width="1.4"/><path class="g" d="M40.4 10c-.2-3 1.2-5.4 3.8-6.4.4 2.8-1 5.2-3.8 6.4zM41.4 11.6c2.6-1.2 5.2-.8 6.6.6-2.4 1.4-5 1.2-6.6-.6z" stroke-width="1.6"/><ellipse class="f" cx="35.6" cy="36.4" rx="8" ry="6" transform="rotate(-14 35.6 36.4)"/><path class="d" d="M32.4 35h.01M37.6 37.6h.01M35 39.6h.01" stroke-width="1.8"/><rect class="k" x="5" y="23" width="13" height="12" rx="2.6" transform="rotate(-10 11.5 29)"/><rect class="k" x="14" y="31" width="12" height="11" rx="2.6" transform="rotate(12 20 36.5)"/><path d="M8 27.6c2.8-.8 5.4-1.2 8-1" stroke-width="1.4"/>',
  gyoza: '<path class="w" d="M16 23c2-7.4 7.6-12 14-12s11.6 4.6 13 12c-4 1.8-8.4 2.8-13 2.8S20 24.8 16 23z"/><path d="M21 17.6c1 1 1.6 2.4 1.6 4.2M26 14.6c.8 1.4 1.2 3.2 1.2 5.2M31.4 13.8c.4 1.6.4 3.6 0 5.6M36.6 16.4c-.6 1.6-1.4 3-2.2 4.6"/><path class="w" d="M4 33c2-8 8-13 15-13s12 5 13.4 13c-4.2 2-9 3-14.2 3S8.2 35 4 33z"/><path d="M9 27c1 1.2 1.8 2.8 1.8 4.8M14 23.4c.8 1.6 1.4 3.4 1.4 5.6M19.4 22.4c.4 1.8.4 4 0 6M25 23.6c-.4 2-1 3.8-2 5.6M29.4 27.4c-.6 1.4-1.4 2.6-2.4 3.8"/><path class="y" d="M4.4 33c4.2 2 9 3 14 3s9.8-1 14-3c-.4 2.6-6.2 4.8-14 4.8S4.8 35.6 4.4 33z"/>',
  tempura: '<path class="y" d="M14 24c4.4-6 11-10.4 18-12 2.6-.6 4.4 1.4 3.6 3.6-2.4 6-8.6 12.6-15 15.4-2.8 1.2-5.4 1-7-.6-1.6-1.6-1.4-4.4.4-6.4z"/><path class="r" d="M34.6 12.4c1.8-2.8 4.6-4.4 8-4.6-.4 1.6-1.2 3-2.4 4 1.8.2 3.4.8 4.6 1.8-2.8 1.4-6 1.6-8.8.8z"/><path class="y" d="M5 37c3.6-5 9-8.6 15-10 2.2-.4 3.8 1.2 3 3.2-2 5-7.2 10.4-12.6 12.8-2.4 1-4.6.8-6-.6-1.2-1.4-1-3.6.6-5.4z"/><path class="r" d="M21.4 27.6c1.6-2.4 4-3.8 7-4-.4 1.4-1 2.6-2 3.4 1.6.2 2.8.6 4 1.6-2.4 1.2-5.2 1.4-7.6.6"/><path class="d" d="M19 22.4h.01M24 19.4h.01M28.4 17.4h.01M21 26h.01M26.4 22.4h.01M10 36.6h.01M14 33.4h.01M17.4 31h.01M12.4 39.4h.01M17.6 35.6h.01" stroke-width="2.2"/>',
  onigiri: '<path class="w" d="M24 5.6c3 0 5 2 7.6 6.4l9 15.6c3 5.4.4 12.4-6.6 12.4H14c-7 0-9.6-7-6.6-12.4l9-15.6C19 7.6 21 5.6 24 5.6z"/><path class="k" d="M16.6 28h14.8v12H16.6z"/><circle class="r" cx="24" cy="19.4" r="2.6"/><path class="d" d="M19 14.6h.01M29 15h.01M17 23h.01M31 23.4h.01M24 11.4h.01" stroke-width="2"/>',
  bento: '<rect class="k" x="4" y="9" width="40" height="31" rx="3"/><rect class="w" x="7.4" y="12.4" width="17" height="24.2" rx="1.6"/><circle class="r" cx="15.9" cy="24.5" r="2.8"/><rect class="g" x="27.6" y="12.4" width="13" height="11.2" rx="1.6"/><path d="M30.6 18.6c.8-1.6 2.6-1.6 3.4 0 .8-1.6 2.6-1.6 3.4 0"/><rect class="y" x="27.6" y="26.4" width="13" height="10.2" rx="1.6"/><path d="M31.4 26.6v10M35.6 26.6v10" stroke-width="1.6"/>',
  edamame: '<g transform="rotate(-32 22 30)"><rect class="g" x="5" y="25" width="34" height="11" rx="5.5"/><path d="M16.2 26v9M27.6 26v9"/></g><g transform="rotate(-32 28 16)"><rect class="g" x="11" y="11" width="32" height="10.4" rx="5.2"/><path d="M21.6 12v8.4M32.2 12v8.4"/></g><path d="M41.2 6.6c.8-1.4 2-2.2 3.6-2.6"/>',
  takoyaki: '<path d="M34 6 29 26"/><circle class="y" cx="13.6" cy="33" r="7.4"/><circle class="y" cx="34.4" cy="33" r="7.4"/><circle class="y" cx="24" cy="27" r="7.8"/><path class="k" d="M6.8 31c1.4-3.6 4.4-5.4 7-5.2 2.8.2 5.4 2 6.4 4.8-2.2 1.2-3.6-.2-5.4.6-1.8.8-3.2-1-4.8-.2-1.4.6-2.2.6-3.2 0z"/><path class="k" d="M27.6 31c1.4-3.6 4.4-5.4 7-5.2 2.8.2 5.4 2 6.4 4.8-2.2 1.2-3.6-.2-5.4.6-1.8.8-3.2-1-4.8-.2-1.4.6-2.2.6-3.2 0z"/><path class="k" d="M16.6 24.6c1.6-3.8 4.6-5.6 7.4-5.6s5.8 1.8 7.4 5.6c-2.2 1.2-3.8-.2-5.6.6-1.8.8-3.4-1-5.2-.2-1.6.6-2.6.4-4-.4z"/><path class="g" d="M11 37h.01M16 38.4h.01M22 32.6h.01M27 33.6h.01M32 38.4h.01M37.4 37.4h.01" stroke-width="2.4"/>',
  donburi: '<path d="M27 4 40 15M32.6 3.4l11 9.6"/><path class="w" d="M8.6 23c0-6 7-10 15.4-10s15.4 4 15.4 10z"/><path class="k" d="M11.4 21c3.6-3 8.6-4.2 12.6-3.8 4.4.4 8.4 2 12 4.6-4 1-8 .2-12.2.4-4.2.2-8.2.6-12.4-1.2z"/><circle class="y" cx="24" cy="17.6" r="3.2"/><path class="g" d="M16 15.6h3M29.4 15.4h3" stroke-width="2.4"/><path class="r" d="M4 23h40c-.4 8.6-7.6 15.4-16.4 15.4h-7.2C11.6 38.4 4.4 31.6 4 23z"/><path d="M9 29h30"/><path d="M17 38.4v3h14v-3"/>',
  sake: '<path class="w" d="M15.6 4.4h6.8v5c0 2.4 7.6 6 7.6 16.4 0 8.4-4 14.6-11 14.6S8 34.2 8 25.8C8 15.4 15.6 11.8 15.6 9.4z"/><path class="r" d="M9.4 20.6h19.2c.6 1.4 1 3 1.2 4.6H8.2c.2-1.6.6-3.2 1.2-4.6z"/><path class="w" d="M30 30h13l-1.8 8.4c-.4 1.6-1.8 2.6-3.4 2.6h-2.6c-1.6 0-3-1-3.4-2.6z"/><path d="M30.6 32.6h11.8"/>',
  matcha: '<path class="g" d="M30 13.6c1-5 5.4-8 10.4-7.4-.8 5-5.4 8-10.4 7.4z"/><path d="M30 13.6c2.8-2.6 6-4.8 9.4-6"/><path class="w" d="M4 22h40c-.4 9-7.6 16-16.4 16h-7.2C11.6 38 4.4 31 4 22z"/><path d="M17.6 38v3.4h12.8V38"/><path class="g" d="M5 22h38c-1 1.8-3.2 2.8-5.4 2.8H10.4C8.2 24.8 6 23.8 5 22z"/><path class="d" d="M14 23.4h.01M20 23.6h.01M27 23.6h.01M33 23.4h.01" stroke-width="1.6"/>',
  dango: '<path d="M7 43 41 7"/><circle class="g" cx="15.4" cy="32.6" r="6.6"/><circle class="w" cx="24" cy="24" r="6.6"/><circle class="r" cx="32.6" cy="15.4" r="6.6"/><path d="M12.6 30.4c.4-1.6 1.4-2.8 3-3.4M21.2 21.8c.4-1.6 1.4-2.8 3-3.4M29.8 13.2c.4-1.6 1.4-2.8 3-3.4" stroke-width="1.6"/>',
  'fish-chips': '<rect class="f" x="27" y="6" width="3.4" height="20" rx="1" transform="rotate(10 28.7 16)"/><rect class="f" x="31.6" y="5" width="3.4" height="21" rx="1" transform="rotate(18 33.3 15.5)"/><rect class="f" x="35.6" y="8" width="3.4" height="18" rx="1" transform="rotate(26 37.3 17)"/><path class="y" d="M4 28.6c4-6.4 10.6-9.6 18.4-9.6 5.2 0 9.4 1.6 12.4 4.2l6.2-4.2c-.6 3.8-.6 7.6 0 11.4l-6.2-4.2c-3 2.6-7.2 4.2-12.4 4.2-7.8 0-14.4-.6-18.4-1.8z"/><path class="d" d="M11 25.4h.01M16 23h.01M21.4 24.6h.01M26.4 23h.01M15 28h.01M24 28.2h.01" stroke-width="2.2"/><path d="M8.6 26.6c.8-.4 1.6-.4 2.4 0" stroke-width="1.6"/><path class="y" d="M14 43.4a9 9 0 0 1 16.6-6.2z"/><path d="M21.6 40.6l-2.4-3.2M24.4 39.2l-.8-3.8" stroke-width="1.4"/>',
  colazione: '<path class="w" d="M4 17.6c0-5 3.8-8 8-7.6 3.2-2.6 8.2-.8 8.8 3.2 3.2 1.2 3.8 5.4 1.2 7.4-.4 3.8-4.4 5.8-8 4.2-4.6 1.8-10-.6-10-7.2z"/><circle class="y" cx="13" cy="17" r="4"/><path d="M11.2 15.6c.4-.8 1-1.4 1.8-1.6" stroke-width="1.4"/><rect class="k" x="26" y="8" width="17" height="7" rx="3.5" transform="rotate(18 34.5 11.5)"/><rect class="k" x="24.6" y="17.6" width="17" height="7" rx="3.5" transform="rotate(18 33.1 21.1)"/><path class="r" d="M5 33c2.6-1.8 5.2.8 7.8-1s5.2.8 7.8-1v5.6c-2.6 1.8-5.2-.8-7.8 1s-5.2-.8-7.8 1z"/><path d="M5.2 35.8c2.6-1.4 5.2.6 7.8-.8s5.2.6 7.8-.8" stroke-width="1.2"/><circle class="r" cx="28" cy="34" r="2.4"/><circle class="r" cx="33" cy="32" r="2.4"/><circle class="r" cx="32.4" cy="37.4" r="2.4"/><circle class="r" cx="37.6" cy="35" r="2.4"/><circle class="r" cx="28.6" cy="39.4" r="2.4"/><circle class="r" cx="37" cy="40.6" r="2.4"/><circle class="r" cx="41.6" cy="38.4" r="2.2"/>',
  'soda-bread': '<path class="f" d="M5 32c0-11 8.6-20 19-20s19 9 19 20c0 3-2.4 5-5.4 5H10.4C7.4 37 5 35 5 32z"/><path d="M24 12.6V37"/><path d="M8 26c5.4 1.6 10.6 2.2 16 2.2s10.6-.6 16-2.2"/><path d="M21 14.4c.4 7 .6 14.6.4 22.4M27 14.4c-.4 7-.6 14.6-.4 22.4" stroke-width="1.2"/><path class="d" d="M13 20h.01M34.6 19.4h.01M15 33h.01M33 33h.01M10.6 29.4h.01M37.4 29.4h.01" stroke-width="1.8"/>',
  'irish-coffee': '<path class="k" d="M12 11h22l-2.2 21c-.3 2.8-2.8 5-5.8 5h-6c-3 0-5.5-2.2-5.8-5z"/><path class="w" d="M11.6 11h22.8l-.8 7.4H12.4z"/><path d="M33.6 15h3c2.6 0 4.6 2 4.6 4.6s-2 4.6-4.6 4.6h-3.8"/><path d="M23 37v4.4M15.6 42.4h14.8"/><path class="d" d="M17.6 14.4h.01M22.4 15.4h.01M27.6 14.2h.01" stroke-width="1.8"/><path d="M15 23.6l1.4 9" stroke-width="1.4"/>',
  stout: '<path class="k" d="M12 8h24l-1 12.4c-.2 2.4 1.6 4.4 1.6 7.4 0 4-1.2 14.2-2.6 14.2H14c-1.4 0-2.6-10.2-2.6-14.2 0-3 1.8-5 1.6-7.4z"/><path class="w" d="M12 8h24l-.5 6.4h-23z"/><path d="M15.4 22c-.4 2-.4 4 0 6" stroke-width="1.4"/>',
  whisky: '<path class="w" d="M8 12h32l-3 26c-.3 2.4-2.3 4-4.6 4H15.6c-2.3 0-4.3-1.6-4.6-4z"/><path class="y" d="M9.6 24h28.8l-1.6 14.2c-.2 1.6-1.6 2.6-3.2 2.6H14.4c-1.6 0-3-1-3.2-2.6z"/><rect class="w" x="13.6" y="19" width="9.4" height="9.4" rx="1.6" transform="rotate(-12 18.3 23.7)"/><rect class="w" x="24.4" y="21" width="9.4" height="9.4" rx="1.6" transform="rotate(10 29.1 25.7)"/><path d="M12.6 16.6 13.4 22" stroke-width="1.4"/>',
  pie: '<path d="M17 4.6c-1.6 2 1.6 3.6 0 5.6M24 3.6c-1.6 2 1.6 3.6 0 5.6"/><path class="f" d="M5 37.4l36-7v4.4c0 1.4-1 2.6-2.4 2.8L7.6 43.4C6.2 43.6 5 42.6 5 41.2z"/><path class="k" d="M5 28.6l36-7.6v9.4l-36 7z"/><path class="d" d="M10 32.6h.01M16 31.6h.01M23 30h.01M30 28.6h.01M36 27.2h.01" stroke-width="2.2"/><path class="f" d="M5 28.6 32.4 12.4c4.8 1.2 8 4.4 8.6 8.6z"/><path d="M15.6 23.6l4.4-2.2M24.4 19.2l4-2M32 18.8l3.4-1" stroke-width="1.6"/><path d="M32.4 12.4c1 1.8.6 3.4 2.2 4.2s3.6 1.4 4 3.4" stroke-width="1.4"/>',
  ostriche: '<path class="w" d="M6 26c0-9 8-16 18-16 8 0 14 4 17 10 2 4 1 9-3 12-4 3-10 5-15 5C12 37 6 33 6 26z"/><path d="M8.4 20.6 5 19M11.6 15.4 9 12.6M17.4 11.4l-1-3.2M25 10l.4-3.2M32.4 11.8 34 9" stroke-width="1.6"/><path class="f" d="M12 25c0-5 5-9 11-9 5 0 9 2.6 10.6 6.4 1 2.4.4 5-1.6 6.6-2.4 2-6 3-9.6 3-6 0-10.4-3-10.4-7z"/><path d="M15.6 24.4c2-2.6 4-3.4 6-2.4 2-1.6 5-1.6 7 .4"/><path class="y" d="M31.4 41.4a9 9 0 0 1 12.6-11.8z"/><path d="M37.4 36.2l-3-2.6M38.6 34.4l-1.4-3.6"/>',
  salsiccia: '<path class="w" d="M5 37c0-3 3-4.6 5.6-3.6 1.4-2.6 5-3 7-.8 2-2.2 6-2 7.6.6 2.4-1.6 6-1 7 1.6 2.6-.6 5 .6 5.8 2.2.4 1 .4 2.4 0 3.4H5.4c-.2-1.2-.4-2.2-.4-3.4z"/><path d="M4 41.4h40"/><rect class="k" x="4" y="17" width="20" height="9.4" rx="4.7" transform="rotate(-18 14 21.7)"/><rect class="k" x="24" y="14" width="20" height="9.4" rx="4.7" transform="rotate(18 34 18.7)"/><path d="M22.4 21.4c1 1.6 3.2 1.6 4.2 0"/><path d="M8.6 20.4c2-1.2 4.2-2 6.4-2.6M29.6 13.4c2.2.4 4.4 1.2 6.4 2.2" stroke-width="1.6"/>',
  // revisione dicembre 2026: acqua, vino, caffè, carni, polpo
  'bicchiere-acqua': '<path class="w" d="M11 7h26l-3 33.2c-.2 2.2-2.1 3.8-4.4 3.8H18.4c-2.3 0-4.2-1.6-4.4-3.8z"/><path d="M12.2 17.6c3.8 1.8 7.8 1.8 11.8 0s8-1.8 11.8 0" stroke-width="1.8"/><path d="M15.6 22.6l1.4 15.4" stroke-width="1.6"/><circle cx="22" cy="31" r="1.4" stroke-width="1.3"/><circle cx="28.4" cy="25.6" r="1.1" stroke-width="1.3"/><circle cx="26.6" cy="36.4" r="1.5" stroke-width="1.3"/><circle cx="30" cy="31.6" r=".9" stroke-width="1.3"/>',
  fetta: '<path class="k" d="M4 19.6c0-6 6.4-10.6 15-11 8.6-.4 14.6 3.6 14.6 9.2 0 5.6-6 10-14.6 10.4C10.4 28.6 4 25.4 4 19.6z"/><path class="r" d="M7.4 19.4c0-4.4 5-7.8 11.6-8.2 6.8-.4 11.4 2.6 11.4 6.8 0 4.2-4.6 7.6-11.2 8C12.4 26.4 7.4 23.8 7.4 19.4z"/><path class="k" d="M12 31c0-7 7.4-12.4 17-13.2 9.4-.8 16.4 3.6 16.4 10.2 0 6.6-6.8 11.8-16 12.6C20 41.4 12 37.6 12 31z"/><path class="r" d="M15.6 30.6c0-5.2 6-9.4 13.6-10 7.6-.6 12.8 2.6 12.8 7.6 0 5-5.2 9-12.8 9.6-7.6.6-13.6-2.2-13.6-7.2z"/><path class="w" d="M20.6 27.6c4.2-2.4 9.2-3.4 14.4-2.6-.6 1.4-1.6 1.8-2.8 1.8-3.8-.4-7.4.2-10.6 1.6-.8.4-1.4-.2-1-.8z"/><path d="M20.4 32.6c4.6.6 9.6.2 14.2-1.2" stroke-width="1.4"/><path d="M41 4.6 34.6 11"/><path class="g" d="M39.6 6.4c-.6-2 .2-3.8 2-4.6.6 2-.2 3.8-2 4.6zM36.6 9.2c-2 .4-3.6-.6-4.2-2.4 2-.4 3.6.6 4.2 2.4zM38.2 7.8c2-.2 3.6.8 4 2.6-2 .2-3.6-.8-4-2.6z" stroke-width="1.4"/>',
  polpo: '<path class="r" d="M14.4 27.6c-4.4 2.6-7.6 6.6-7 11 .4 2.6 3.6 3 4.6.8.8-1.8-.4-3.4.8-5.2 1.2-1.8 3.6-3.2 5.2-4.6z"/><path class="r" d="M19.6 30c-1.4 4-1.2 8.2.8 11.2 1.2 1.8 3.8 1 3.8-1 0-1.6-1.6-2.8-1.4-4.8.2-1.8 1.2-3.6 1.4-5.4z"/><path class="r" d="M28.4 30c1.4 4 1.2 8.2-.8 11.2-1.2 1.8-3.8 1-3.8-1 0-1.6 1.6-2.8 1.4-4.8-.2-1.8-1.2-3.6-1.4-5.4z"/><path class="r" d="M33.6 27.6c4.4 2.6 7.6 6.6 7 11-.4 2.6-3.6 3-4.6.8-.8-1.8.4-3.4-.8-5.2-1.2-1.8-3.6-3.2-5.2-4.6z"/><path class="r" d="M11.6 22.6C11.6 13 17 6 24 6s12.4 7 12.4 16.6c0 4.4-2.2 7.2-5.6 8.4H17.2c-3.4-1.2-5.6-4-5.6-8.4z"/><circle class="w" cx="19.4" cy="21" r="2.8"/><circle class="w" cx="28.6" cy="21" r="2.8"/><path class="d" d="M19.8 21.6h.01M29 21.6h.01" stroke-width="2.6"/><path d="M21 26.4c2 1.2 4 1.2 6 0" stroke-width="1.6"/><circle class="w" cx="10.2" cy="36.8" r="1" stroke-width="1.1"/><circle class="w" cx="21.4" cy="38.4" r="1" stroke-width="1.1"/><circle class="w" cx="26.6" cy="38.4" r="1" stroke-width="1.1"/><circle class="w" cx="37.8" cy="36.8" r="1" stroke-width="1.1"/><path d="M16.4 12.6c-1.4 1.8-2.2 3.8-2.4 6" stroke-width="1.6"/>',
  'vino-bianco': '<path class="w" d="M15 43c0-1.7 4-3 9-3s9 1.3 9 3z"/><path d="M24 30v10"/><path class="w" d="M15.6 4h16.8c1.4 7 1.4 14-.6 19.2C30.2 27.4 27.4 30 24 30s-6.2-2.6-7.8-6.8c-2-5.2-2-12.2-.6-19.2z"/><path class="y" d="M15.2 13.4h17.6c0 3.6-.4 6.8-1.4 9.4C30 27 27.4 30 24 30s-6-3-7.4-7.2c-1-2.6-1.4-5.8-1.4-9.4z"/><path d="M18.6 7.6c-.4 1.8-.5 3.6-.3 5.2" stroke-width="1.6"/><circle cx="27" cy="23" r=".9" stroke-width="1.2"/><circle cx="22" cy="19.6" r=".8" stroke-width="1.2"/>',
  americano: '<path d="M16 4.6c-1.6 2 1.6 3.6 0 5.6M22 3.6c-1.6 2 1.6 3.6 0 5.6M28 4.6c-1.6 2 1.6 3.6 0 5.6"/><path d="M34 18.6h3c2.8 0 5 2.2 5 5s-2.2 5-5 5h-3"/><path class="w" d="M9 13h25v24.4c0 3.6-2.8 6.4-6.4 6.4H15.4c-3.6 0-6.4-2.8-6.4-6.4z"/><path class="k" d="M10.2 14h22.6c0 1.4-5 2.6-11.3 2.6s-11.3-1.2-11.3-2.6z"/><path class="r" d="M9 25h25v6H9z"/><path d="M13 35.6v3" stroke-width="1.6"/>',
};

/** chiavi valide, per l'editor del gestionale e per i test */
export const FOOD_ICON_KEYS = Object.keys(I);
// chiavi tolte, ancora valide nei menu già salvati: si disegnano con un'altra illustrazione
const ALIAS = { spina: 'birra' };

/** nomi delle illustrazioni, per la scelta a mano nell'editor del gestionale */
export const FOOD_ICON_LABELS = {"pizza":"Pizza (spicchio)","pizza-tonda":"Pizza intera","burger":"Hamburger","patatine":"Patatine","pasta":"Pasta (ciotola)","spaghetti":"Spaghetti","risotto":"Risotto","insalata":"Insalata","bistecca":"Bistecca / carni e secondi","pollo":"Pollo","pesce":"Pesce","gamberi":"Gamberi / crostacei","kebab":"Kebab","spiedino":"Spiedino","wrap":"Wrap / rotolo","piadina":"Piadina","maki":"Sushi (maki)","nigiri":"Nigiri / sashimi","ramen":"Ramen / noodle","zuppa":"Zuppa","panino":"Panino","hotdog":"Hot dog","fritti":"Fritti","gelato":"Gelato (cono)","coppetta":"Gelato (coppetta)","torta":"Torta","cupcake":"Cupcake / pasticcino","cornetto":"Cornetto","ciambella":"Ciambella","biscotti":"Biscotti","coppa":"Dolce al cucchiaio","caffe":"Caffè espresso","te":"Tè","vino":"Vino rosso (calice)","bollicine":"Bollicine","birra":"Birra (boccale)","pinta":"Birra (pinta)","luppolo":"Luppolo","cocktail":"Cocktail","spritz":"Spritz","bibita":"Bibita","acqua":"Acqua (bottiglia)","formaggi":"Formaggi","pane":"Pane","uovo":"Uovo","cloche":"Ingredienti (generico)","lasagna":"Lasagne","ravioli":"Ravioli / pasta ripiena","gnocchi":"Gnocchi","tiramisu":"Tiramisù","cannolo":"Cannolo","bruschetta":"Bruschetta","arancino":"Arancino","salumi":"Salumi","mozzarella":"Mozzarella / caprese","baguette":"Baguette","crepe":"Crêpe","quiche":"Quiche / torta salata","escargot":"Escargot (lumache)","macaron":"Macaron","creme-brulee":"Crème brûlée","eclair":"Éclair","croque":"Croque-monsieur","cozze":"Cozze / moules","cocotte":"Stufato (carne e verdure)","gyoza":"Gyoza / ravioli al vapore","tempura":"Tempura","onigiri":"Onigiri","bento":"Bento","edamame":"Edamame","takoyaki":"Takoyaki","donburi":"Donburi (ciotola di riso)","sake":"Sake","matcha":"Matcha","dango":"Mochi / dango","fish-chips":"Fish and chips","colazione":"Colazione irlandese","soda-bread":"Soda bread","irish-coffee":"Irish coffee","stout":"Stout (pinta scura)","whisky":"Whisky / whiskey","pie":"Pie (fetta di pasticcio)","ostriche":"Ostriche","salsiccia":"Salsicce","bicchiere-acqua":"Bicchiere d'acqua","fetta":"Fetta di carne / arrosto","polpo":"Polpo","vino-bianco":"Vino bianco (calice)","americano":"Caffè americano / cappuccino"};

/** l'icona come SVG; `ring` la mette in un cerchio sottile (seconda variante della tavola) */
export function foodIcon(key) {
  const body = I[key] || I[ALIAS[key]];
  if (!body) return '';
  return `<svg class="fi" viewBox="0 0 48 48" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${body}</svg>`;
}

// ---------- scelta automatica dal nome del piatto e della sezione ----------
// Prima la FORMA del prodotto (piadina, kebab, burger, pizza, birra…): una piadina ha sempre la piadina,
// qualunque sia la farcitura; un burger il burger; una birra il boccale. Si cerca nel nome e poi nel titolo
// della sezione ("Piadine classiche" → tutte piadine). Poi gli ingredienti, nell'ordine qui sotto.
const STRONG = [
  ['fish-chips', /\bfish ?(and|&|n'|e) ?chips\b/],
  ['patatine', /\b(patatin|fries|chips|patate fritte)/],
  ['croque', /\bcroque[ -]?(monsieur|madame)?\b/],
  ['panino', /\b(panin|toast|tramezz|sandwich|club sandwich|bagel|tost|pulled pork)/],
  ['hotdog', /\b(hot ?dog|chili dog)/],
  ['piadina', /\b(piadin|piada|crescion|cassone|cassoni)/],
  ['wrap', /\b(wrap|burrito|rotol)/],
  ['kebab', /\b(kebab|kebap|doner|gyros|shawarma|durum|iskender)/],
  ['burger', /\b(burger|hamburger|cheeseburger|smash)/],
  ['pizza-tonda', /\b(lahmacun|pide)\b/],
  ['pizza', /\b(pizz(a|e|etta|ette|eria)\b|margherita|marinara|diavola|capricciosa|calzone|montanara)/],
  ['nigiri', /\b(nigiri|sashimi|gunkan|temaki)\b/],
  ['maki', /\b(sushi|maki|uramaki|hosomaki|futomaki|roll|california|dragon)\b/],
  ['ramen', /\b(ramen|udon|soba|pho|noodle)/],
  ['torta', /\b(tortin|tort[ae]\b)/],
  ['irish-coffee', /\birish coffee\b/],
  ['stout', /\b(stout|guinness|murphy'?s|beamish|porter)\b/],
  ['birra', /\b(birr[ae]\b|birrific|beer|boccal|spina|pint)|\b(ipa|apa|neipa|weiss|weizen|lager|pils|ale|blanche|tripel|dubbel|saison|bock|helles|barley wine|radler|analcolica)\b/],
  ['gelato', /\b(gelat|sorbett|granit|affogato|cono|coppetta)/],
];
// l'ordine conta: le parole più precise prima di quelle generiche
const RULES = [
  ['cloche', /\b(foie gras|terrin|pat[eé]\b|amuse)/],
  ['colazione', /\b(full irish|irish breakfast|english breakfast|full english|fry[ -]?up|colazione (irlandese|inglese))/],
  ['bento', /\bbento\b/],
  ['donburi', /\b(donburi|katsudon|gyudon|oyakodon|tendon|unadon|kaisendon|chirashi)\b/],
  ['onigiri', /\bonigir/],
  ['gyoza', /\b(gyoza|gyouza|jiaozi|dumpling|raviol\w* (al vapore|giappones\w*|cines\w*))/],
  ['tempura', /\b(tempura|ebi fur?y)/],
  ['takoyaki', /\btakoyaki/],
  ['edamame', /\bedamame/],
  ['dango', /\b(mochi|dango|daifuku)/],
  ['lasagna', /\b(lasagn|vincisgrass|parmigiana di melanzane)/],
  ['ravioli', /\b(raviol|tortell|agnolott|cappellett|plin\b|anolin|culurgion|mezzelun|casoncell)/],
  ['gnocchi', /\b(gnocch|gnudi|chicche)/],
  ['tiramisu', /\btiramis/],
  ['cannolo', /\bcannol/],
  ['arancino', /\b(aranc[ie]n|suppl[iì])/],
  ['bruschetta', /\b(bruschett|crostin)/],
  ['escargot', /\b(escargot|lumach|snail)/],
  ['cozze', /\b(cozz|moules?\b|mussel|impepata)/],
  ['ostriche', /\b(ostric|huitre|oyster)/],
  ['quiche', /\b(quiche|tarte (salee|flambee)|flammkuchen|torta salata|tortino salato)/],
  ['crepe', /\b(crep|galette|crespell)/],
  ['croque', /\bcroque/],
  ['macaron', /\bmacaron/],
  ['creme-brulee', /\b(creme brulee|crema catalana|creme caramel)/],
  ['eclair', /\beclair/],
  ['baguette', /\b(baguette|jambon[ -]beurre)/],
  ['soda-bread', /\b(soda bread|brown bread|wheaten bread)/],
  ['pie', /\b(shepherd'?s pie|cottage pie|pot pie|pies?\b|hachis parmentier)/],
  ['cocotte', /\b(stew|stufat|spezzatin|goulash|gulasch|bourguignon|coq\b|blanquette|pot[ -]au[ -]feu|cassoulet|daube|ragout|cocotte|coddle|tajine)/],
  ['zuppa', /\b(zupp(?!a inglese)|minestr|vellutat|miso|brodo|soup|soupe|chowder|ribollita|gazpacho|bisque|veloute)/],
  ['spiedino', /\b(spiedin|adana|shish|arrosticin|skewer|yakitori|kofte|köfte)/],
  ['fritti', /\b(fritt|falafel|polpett|crocch|nugget|olive ascolane|anelli|karaage|katsu|tonkatsu|panelle|mozzarell(a|ine) in carrozza)/],
  ['risotto', /\b(risott|paella|riso|pilaf)/],
  ['spaghetti', /\b(spaghett|linguin|bucatin|tagliolin|tagliatell|fettuccin|pappardell|carbonara|amatriciana|cacio e pepe|vongole)/],
  ['pasta', /\b(pasta|pennette|penne|rigaton|paccher|orecchiett|fusill|maccheron|cannellon|bigoli|pici|trofie|strozzapret)/],
  ['insalata', /\b(insalat|salad|pok[eé]|caesar|verdur|contorn|tabul|hummus|cous ?cous|wakame|ratatouille|mezze|baba ganoush)/],
  ['fetta', /\b(vitello tonnato|vitel tonne)/],   // prima del pesce: il tonno qui è la salsa
  ['polpo', /\b(polpo|polpi|polipo|polipi|polipett|moscardin|octop|pulpo|poulpe)/],
  ['gamberi', /\b(gamber|capesant|cappesant|scamp|aragost|astice|crostace|mazzancoll|crudo di mare|plateau|vongol|frutti di mare|calamar|seppi)/],
  ['pesce', /\b(pesce|caviale|salmon|tonn|branzin|orata|spigol|baccal|merluzz|rombo|ricciola|alici|acciugh|sardin|sarde|trota|pescato|fish)/],
  ['pollo', /\b(canard|magret|duck|poulet|pollo|piccion|quaglia|conigli|chicken|alett|tacchin|anatra|faraona)/],
  ['fetta', /\b(arrost|tagliat|roast|rosbif|vitello tonnato|vitel tonne|carpaccio|porchetta|brasat|fesa|carne salada|sliced|rosticciana|cappello del prete)/],
  ['bistecca', /\b(bistecc|fassona|battuta|stinco|filett|manzo|costat|fiorentina|steak|entrec|carne|vitell|maial|agnell|guancia|ossobuc|cotolett|tartare|wagyu|picanha|ribs|costin|pulled)/],
  ['salsiccia', /\b(salsicc|sausage|bangers|saucisse|luganeg|cotechin|zampone|wurstel|w[uü]rst|bratwurst|currywurst)/],
  ['salumi', /\b(salum|prosciutt|salam|mortadell|bresaol|speck|culatell|lardo\b|affettat|charcuterie|jambon|nduja|tagliere(?! di formagg))/],
  ['mozzarella', /\b(mozzarell|caprese|burrat|bufala|fior di latte)/],
  ['formaggi', /\b(formagg|tagliere|cheese\b|fromage|parmigian|pecorin|gorgonzol)/],
  ['uovo', /\b(uov|eggs?\b|œuf|oeuf|huevo|omelett|frittat|benedict|meurette|cocotte d'?oeuf)/],
  ['cornetto', /\b(cornett|brioche|croissant|pain au chocolat|sfogliat|krapfen|bombolon)/],
  ['ciambella', /\b(ciambell|donut|graffa|zeppol)/],
  ['biscotti', /\b(biscott|cookie|pasticcin|frollin|cantucc|amaretti|mignon|madeleine)/],
  ['cupcake', /\b(cupcake|muffin|bign[eè]|choux|profiterol)/],
  ['coppa', /\b(panna cotta|mousse|semifredd|coppa|zuppa inglese|parfait)/],
  ['torta', /\b(tort|cheesecake|crostat|babà|baba|sacher|strudel|dolce|dessert|pastiera|millefoglie|tarte|brownie|cake|dolci|baklava|kunefe|lokum)/],
  ['americano', /\b(americano|caff[eè] lungo|caffe filtro|filter coffee|long black|brewed coffee|coffee|cappuccin|latte macchiato|caff[eè] latte|caffellatte|flat white|cioccolata calda|hot chocolate|chocolat chaud|mocaccino|mochaccino)/],
  ['caffe', /\b(caff|espresso|ristretto|macchiat|ginseng|marocchino|cortado|orzo|deca|decaf)/],
  ['matcha', /\bmatcha/],
  ['te', /\b(t[eè]|tea|tisan|infus|matcha|chai)\b/],
  ['bollicine', /\b(prosecc|champagne|franciacorta|spumant|bollicin|metodo classico|trentodoc|cava)/],
  ['spritz', /\b(spritz|aperol|hugo|americano|sangria|bellini|rossini)/],
  ['cocktail', /\b(cocktail|negroni|martini|mojito|margarita|daiquiri|old fashioned|manhattan|sour|gin|vodka|rum|tequila|mezcal|amaro|liquor|distillat|grappa|mocktail)/],
  ['whisky', /\b(whiske?y|bourbon|scotch|single malt|jameson|bushmills|redbreast|tullamore)/],
  ['sake', /\b(sake|nihonshu|junmai|ginjo|daiginjo|umeshu)\b/],
  ['vino-bianco', /\b(vin[oi] bianc|bianco|bianchi|blanc|white wine|soave|trebbiano|pignoletto|verdicchio|falanghina|riesling|chardonnay|sauvignon|pinot grigio|pinot bianco|gewurz|vermentino|albana|gavi|greco|fiano|ribolla|muller|grillo|passerina|pecorino d|lugana|arneis|moscato|viognier|chablis|sancerre|muscadet|albarino|verdejo)/],
  ['vino', /\b(vino|vini|cantina|calice|soave|albana|trebbiano|pignoletto|verdicchio|falanghina|primitivo|montepulciano|dolcetto|barbera|riesling|chardonnay|sauvignon|pinot|gewurz|barolo|chianti|brunello|amarone|vermentino|lambrusco|sangiovese|nebbiolo|wine)/],
  ['bicchiere-acqua', /\b(bicchier\w* (d'?|di )acqua|acqua (al bicchiere|microfiltrat\w*|del rubinetto|di rubinetto|alla spina)|glass of water|tap water|carafe d'eau|verre d'eau)/],
  ['acqua', /\b(acqua|water|naturale|frizzante|eau min|eau plate|eau gaz)/],
  ['bibita', /\b(bibit|da bere|bevand|drinks|milkshake|frapp|coca|cola|fanta|sprite|aranciat|limonat|soda|succo|spremut|estathe|tè freddo|ice tea|smoothie|frullat|centrifug|chinotto|ginger|tonica|ayran|lassi|bubble)/],
  ['pane', /\b(pane|pretzel|pan |grissin|coperto|focaccia|pita)/],
];

// "Stinco alla birra", "Babà al rum": l'ingrediente non è il prodotto
const COOKED_IN = / (alla|al|allo|all'|alle|con la|con il|in pastella alla|nella|nel|au|a la|aux|and) (birra|vino|vin|rum|whisky|whiskey|cognac|porto|marsala|prosecco|champagne|caffe|cola|sake|guinness|stout|beer|biere) /g;
const INGREDIENT = new Set(['bistecca', 'pollo', 'pesce', 'gamberi', 'formaggi', 'uovo', 'pane', 'cloche', 'salsiccia', 'salumi', 'mozzarella']);
const HOUSE = new Set(['pizza', 'piadina', 'burger', 'kebab']);
const TOPPING = new Set(['patatine', 'hotdog']);   // nel nome di una pizza o di una piadina sono il condimento
const first = (rules, t) => { if (!t.trim()) return ''; for (const [key, re] of rules) if (re.test(t)) return key; return ''; };
const clean = (v) => ` ${fold(v)} `.replace(COOKED_IN, ' ');
const fold = (v) => String(v ?? '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/\s+/g, ' ');

/**
 * Icona del piatto: quella scelta nell'editor (it.icon); altrimenti la forma del prodotto dal nome o dalla
 * sezione, poi gli ingredienti dal nome, dalla sezione, dalla descrizione. 'none' = nessuna icona.
 */
export function iconFor(it, sectionTitle = '', fallback = 'cloche', kind = '') {
  if (it && typeof it.icon === 'string') {
    if (it.icon === 'none') return '';
    if (I[it.icon]) return it.icon;
  }
  const [name, sec, desc] = [it?.name, sectionTitle, it?.description].map(clean);
  // 1. la forma del prodotto, dal nome o dalla sezione. "Wurstel e patatine" in una pizzeria è una pizza:
  //    patatine e wurstel nel nome sono il condimento, se la sezione dice pizza, piadina, burger o kebab
  const kName = first(STRONG, name), kSec = first(STRONG, sec);
  if (kName) return HOUSE.has(kSec) && TOPPING.has(kName) ? kSec : kName;
  if (kSec) return kSec;
  // 2. il tipo di piatto (fritti, insalata, dolce, bevanda…) dal nome o dalla sezione
  const kn = first(RULES, name), ks = first(RULES, sec);
  if (kn && !INGREDIENT.has(kn)) return kn;
  if (ks && !INGREDIENT.has(ks)) return ks;
  // 3. in una pizzeria, piadineria, hamburgeria o kebab i piatti senza indizi sono il prodotto della casa
  if (kind && I[kind]) return kind;
  return kn || ks || first(RULES, desc) || fallback;
}

/** prodotto della casa: pizza, piadina, burger o kebab, se è la forma di almeno 4 piatti e della metà di quelli riconosciuti */
export function menuKind(sections) {
  const n = {}; let tot = 0;
  for (const s of Array.isArray(sections) ? sections : []) {
    for (const it of Array.isArray(s?.items) ? s.items : []) {
      const k = first(STRONG, clean(it?.name)) || first(STRONG, clean(s?.title));
      if (!k) continue;
      tot++;
      if (HOUSE.has(k)) n[k] = (n[k] || 0) + 1;
    }
  }
  const [k, c] = Object.entries(n).sort((a, b) => b[1] - a[1])[0] || [];
  return k && c >= 4 && c * 2 >= tot ? k : '';
}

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
  bistecca: '<path class="k" d="M7 25c0-8 7-12.6 16-12.8 9.6-.2 18 3.6 18 11.4 0 8.4-8 13-18 13.2C14 37 7 33 7 25z"/><path class="f" d="M11.4 25c0-5.4 5.4-8.6 12.2-8.6 7.4 0 13 2.8 13 7.8 0 5.6-6 8.8-13.4 8.8-6.8 0-11.8-2.8-11.8-8z"/><path d="M16 29l8-10M21 31l9.6-11.4M27 31.6l6.6-7.8"/>',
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
  caffe: '<path d="M18 4.4c-1.6 2 1.6 3.6 0 5.6M24 3.4c-1.6 2 1.6 3.6 0 5.6M30 4.4c-1.6 2 1.6 3.6 0 5.6"/><path class="w" d="M9 15h26v11c0 6.6-5.4 11-13 11S9 32.6 9 26z"/><path d="M35 18h3c3 0 5 2 5 4.6s-2 4.6-5 4.6h-3.4"/><path class="k" d="M11 16.6c3.6 1.6 18.4 1.6 22 0"/><path class="f" d="M4 39c0 2 4 3.4 18 3.4S40 41 40 39"/>',
  te: '<path d="M30 6v12"/><rect class="y" x="26.6" y="4" width="7" height="6" rx="1"/><path class="w" d="M8 18h28v8c0 6.6-5.6 11-14 11S8 32.6 8 26z"/><path d="M36 20h2.4c2.6 0 4.6 2 4.6 4.4s-2 4.4-4.6 4.4H35"/><path class="f" d="M4 39c0 2 4 3.4 18 3.4S40 41 40 39"/>',
  vino: '<path class="w" d="M14 5h20c1.4 11-3 18.6-10 19.6C17 23.6 12.6 16 14 5z"/><path class="r" d="M13.6 12.6h20.8c-.6 6.6-4.6 11.4-10.4 12-5.8-.6-9.8-5.4-10.4-12z"/><path d="M24 24.6V41M16.4 42h15.2"/>',
  bollicine: '<path class="y" d="M18.6 4h10.8c.8 11-.4 20-5.4 21-5-1-6.2-10-5.4-21z"/><path d="M24 25v16M17 42h14"/><path class="d" d="M22 11h.01M25.6 15h.01M23 19h.01M26 8.6h.01" stroke-width="2"/>',
  birra: '<path class="y" d="M9 14h22v24c0 2.2-1.8 4-4 4H13c-2.2 0-4-1.8-4-4z"/><path d="M31 18h4.4c2.6 0 4.6 2 4.6 4.6v6.8c0 2.6-2 4.6-4.6 4.6H31"/><path d="M15 21v15M20 21v15M25 21v15"/><path class="w" d="M7.6 15.6c-2.6-1-2.6-5 .4-5.6.6-3.6 4.6-5.4 7.6-3.6 1.6-2.4 5.6-2.4 7.2 0 3-1.6 7 0 7 3.6 2.6.6 3 4.4.4 5.6z"/>',
  pinta: '<path class="y" d="M11 12h26l-3 30H14z"/><path class="w" d="M10 13.4c-2.2-1-2-4.6.6-5.2.8-3 4.4-4.4 7-2.6 1.8-2 5.4-2 7 .2 2.4-1.8 6.4-.6 6.8 2.4 2.6.4 3.8 2.6 2.8 4.6-.4.8-1.2 1.2-2 1.4z"/><path d="M14 24h20"/><path class="d" d="M20 30h.01M26 34h.01M22.4 37h.01" stroke-width="2"/>',
  spina: '<path class="k" d="M15 4h8v13h-8z"/><path d="M19 17v4"/><path class="w" d="M8 21h28c1.6 0 3 1.4 3 3v3H5v-3c0-1.6 1.4-3 3-3z"/><path d="M30 27v5"/><path class="y" d="M22 33h16l-1.8 11H23.8z"/><path class="w" d="M22 34c0-2.6 2.4-3.4 4-2.4 1.4-1.6 4.4-1.6 5.6 0 1.6-1 4.4-.4 4.4 2.4z"/>',
  luppolo: '<path class="g" d="M24 10c-6 2.4-9 8-9 14.4C15 33 19 40 24 42c5-2 9-9 9-17.6 0-6.4-3-12-9-14.4z"/><path d="M17.4 18.4c4.4 2 8.8 2 13.2 0M15.6 25.6c5.4 2.4 11.4 2.4 16.8 0M17 33c4.6 2 9.4 2 14 0"/><path d="M24 10c0-3 1.6-5.6 4.6-6.6"/>',
  cocktail: '<path class="w" d="M6 9h36L24 27z"/><path class="r" d="M10.6 13.6h26.8L24 27z"/><path d="M24 27v13M16 41h16"/><path d="M30 4l-6 13"/><circle class="g" cx="22.6" cy="19.4" r="2.4"/><path d="M33 4.4 38 4"/>',
  spritz: '<path class="r" d="M13 16h22v20c0 3.4-2.6 6-6 6h-10c-3.4 0-6-2.6-6-6z"/><path class="w" d="M13 16h22v5H13z"/><circle class="y" cx="31" cy="15" r="5.4"/><path d="M31 9.6v10.8M25.6 15h10.8"/><path d="M20 4l3 24"/>',
  bibita: '<path class="r" d="M12 15h24l-3 27H15z"/><path class="w" d="M10 11h28v4H10z"/><path d="M27 11 29.6 3H36"/><path d="M14 22h20"/>',
  acqua: '<path class="w" d="M19 4h10v5c0 1.6 4 3 4 7.6V40c0 1.6-1.4 3-3 3H18c-1.6 0-3-1.4-3-3V16.6C15 12 19 10.6 19 9z"/><path d="M19 7h10"/><path class="y" d="M15 22h18v10H15z"/>',
  formaggi: '<path class="y" d="M4 30 30 12l14 6v16L4 38z"/><path d="M4 30h40"/><circle class="w" cx="14" cy="34" r="2"/><circle class="w" cx="26" cy="33.6" r="2.6"/><circle class="w" cx="37" cy="23.6" r="2"/><circle class="w" cx="35.6" cy="33.6" r="1.6"/>',
  pane: '<path class="f" d="M5 30c0-9 8.6-16 19-16s19 7 19 16c0 3.4-2 5.4-5 5.4H10c-3 0-5-2-5-5.4z"/><path d="M14 22l4 5M22 19.6l4 5M30 19.6l4 5"/>',
  uovo: '<ellipse class="w" cx="24" cy="26" rx="19" ry="14"/><circle class="y" cx="22" cy="24" r="6.4"/><path d="M19 21.6c1-1.2 2.4-1.8 3.8-1.6"/>',
  cloche: '<path class="w" d="M7 33c0-9.4 7.6-17 17-17s17 7.6 17 17z"/><path d="M24 12.6V16"/><circle class="f" cx="24" cy="10.4" r="2.4"/><path d="M4 33h40v2c0 1.6-1.4 3-3 3H7c-1.6 0-3-1.4-3-3z"/><path d="M14 26c1.4-2.6 3.6-4.6 6.4-5.6"/>',
};

/** chiavi valide, per l'editor del gestionale e per i test */
export const FOOD_ICON_KEYS = Object.keys(I);

/** nomi delle illustrazioni, per la scelta a mano nell'editor del gestionale */
export const FOOD_ICON_LABELS = {"pizza": "Pizza (spicchio)", "pizza-tonda": "Pizza intera", "burger": "Hamburger", "patatine": "Patatine", "pasta": "Pasta (ciotola)", "spaghetti": "Spaghetti", "risotto": "Risotto", "insalata": "Insalata", "bistecca": "Carne / bistecca", "pollo": "Pollo", "pesce": "Pesce", "gamberi": "Gamberi / crostacei", "kebab": "Kebab", "spiedino": "Spiedino", "wrap": "Wrap / rotolo", "piadina": "Piadina", "maki": "Sushi (maki)", "nigiri": "Nigiri / sashimi", "ramen": "Ramen / noodle", "zuppa": "Zuppa", "panino": "Panino", "hotdog": "Hot dog", "fritti": "Fritti", "gelato": "Gelato (cono)", "coppetta": "Gelato (coppetta)", "torta": "Torta", "cupcake": "Cupcake / pasticcino", "cornetto": "Cornetto", "ciambella": "Ciambella", "biscotti": "Biscotti", "coppa": "Dolce al cucchiaio", "caffe": "Caffè", "te": "Tè", "vino": "Vino", "bollicine": "Bollicine", "birra": "Birra (boccale)", "pinta": "Birra (pinta)", "spina": "Spina della birra", "luppolo": "Luppolo", "cocktail": "Cocktail", "spritz": "Spritz", "bibita": "Bibita", "acqua": "Acqua", "formaggi": "Formaggi", "pane": "Pane", "uovo": "Uovo", "cloche": "Piatto (generico)"};

/** l'icona come SVG; `ring` la mette in un cerchio sottile (seconda variante della tavola) */
export function foodIcon(key) {
  const body = I[key];
  if (!body) return '';
  return `<svg class="fi" viewBox="0 0 48 48" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${body}</svg>`;
}

// ---------- scelta automatica dal nome del piatto e della sezione ----------
// Prima la FORMA del prodotto (piadina, kebab, burger, pizza, birra…): una piadina ha sempre la piadina,
// qualunque sia la farcitura; un burger il burger; una birra il boccale. Si cerca nel nome e poi nel titolo
// della sezione ("Piadine classiche" → tutte piadine). Poi gli ingredienti, nell'ordine qui sotto.
const STRONG = [
  ['patatine', /\b(patatin|fries|chips|patate fritte)/],
  ['panino', /\b(panin|toast|tramezz|sandwich|club sandwich|bagel|tost|pulled pork)/],
  ['hotdog', /\b(hot ?dog|chili dog|wurstel|bratwurst)/],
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
  ['birra', /\b(birr[ae]\b|birrific|beer|boccal|spina|pint)|\b(ipa|apa|neipa|stout|porter|weiss|weizen|lager|pils|ale|blanche|tripel|dubbel|saison|bock|helles|barley wine|radler|analcolica)\b/],
  ['gelato', /\b(gelat|sorbett|granit|affogato|cono|coppetta)/],
];
// l'ordine conta: le parole più precise prima di quelle generiche
const RULES = [
  ['cloche', /\b(foie gras|terrin|pat[eé]\b|amuse)/],
  ['zuppa', /\b(zupp(?!a inglese)|minestr|vellutat|miso|brodo|soup|ribollita|gazpacho)/],
  ['spiedino', /\b(spiedin|adana|shish|arrosticin|skewer|yakitori|kofte|köfte)/],
  ['fritti', /\b(fritt|falafel|polpett|arancin|crocch|supplì|suppli|nugget|olive ascolane|anelli|tempura|gyoza|karaage|panelle|mozzarell(a|ine) in carrozza)/],
  ['risotto', /\b(risott|paella|riso|pilaf)/],
  ['spaghetti', /\b(spaghett|linguin|bucatin|tagliolin|tagliatell|fettuccin|pappardell|carbonara|amatriciana|cacio e pepe|vongole)/],
  ['pasta', /\b(pasta|pennette|penne|rigaton|paccher|orecchiett|ravioli|tortell|agnolott|cappellett|gnocch|lasagn|fusill|maccheron|cannellon|tortelloni|plin|bigoli|pici|trofie|strozzapret)/],
  ['insalata', /\b(insalat|salad|pok[eé]|caesar|verdur|contorn|tabul|hummus|cous ?cous|edamame|wakame|mezze|baba ganoush)/],
  ['gamberi', /\b(gamber|capesant|cappesant|scamp|aragost|astice|crostace|mazzancoll|ostric|crudo di mare|plateau|cozze|vongol|frutti di mare|polpo|calamar|seppi)/],
  ['pesce', /\b(pesce|caviale|salmon|tonn|branzin|orata|spigol|baccal|merluzz|rombo|ricciola|alici|acciugh|sardin|sarde|trota|pescato|fish)/],
  ['pollo', /\b(pollo|piccion|quaglia|conigli|chicken|alett|tacchin|anatra|faraona)/],
  ['bistecca', /\b(bistecc|fassona|battuta|stinco|arrost|filett|tagliat|manzo|costat|fiorentina|steak|entrec|carne|vitell|maial|agnell|guancia|brasat|ossobuc|cotolett|tartare|wagyu|picanha|ribs|costin|pulled)/],
  ['formaggi', /\b(formagg|tagliere|cheese\b|burrat|parmigian|pecorin|gorgonzol)/],
  ['uovo', /\b(uov|egg|omelett|frittat|benedict)/],
  ['cornetto', /\b(cornett|brioche|croissant|sfogliat|krapfen|bombolon)/],
  ['ciambella', /\b(ciambell|donut|graffa|zeppol)/],
  ['biscotti', /\b(biscott|cookie|pasticcin|macaron|frollin|cantucc|amaretti|mignon)/],
  ['cupcake', /\b(cupcake|muffin|bign[eè]|choux|profiterol)/],
  ['coppa', /\b(tiramis|panna cotta|mousse|semifredd|coppa|crema catalana|zuppa inglese|mochi|parfait)/],
  ['torta', /\b(tort|cheesecake|crostat|babà|baba|cannol|sacher|strudel|dolce|dessert|pastiera|millefoglie|tarte|brownie|cake|dolci|baklava|kunefe|lokum)/],
  ['caffe', /\b(caff|espresso|cappuccin|latte macchiato|macchiat|ginseng|marocchino|americano|cortado|orzo|cioccolata calda|flat white)/],
  ['te', /\b(t[eè]|tea|tisan|infus|matcha|chai)\b/],
  ['bollicine', /\b(prosecc|champagne|franciacorta|spumant|bollicin|metodo classico|trentodoc|cava)/],
  ['spritz', /\b(spritz|aperol|hugo|americano|sangria|bellini|rossini)/],
  ['cocktail', /\b(cocktail|negroni|martini|mojito|margarita|daiquiri|old fashioned|manhattan|gin|vodka|rum|whisk|tequila|mezcal|amaro|liquor|distillat|grappa|sake|saké|mocktail)/],
  ['vino', /\b(vino|vini|cantina|calice|soave|albana|trebbiano|pignoletto|verdicchio|falanghina|primitivo|montepulciano|dolcetto|barbera|riesling|chardonnay|sauvignon|pinot|gewurz|barolo|chianti|brunello|amarone|vermentino|lambrusco|sangiovese|nebbiolo|wine)/],
  ['acqua', /\b(acqua|water|naturale|frizzante)/],
  ['bibita', /\b(bibit|da bere|bevand|drinks|milkshake|frapp|coca|cola|fanta|sprite|aranciat|limonat|soda|succo|spremut|estathe|tè freddo|ice tea|smoothie|frullat|centrifug|chinotto|ginger|tonica|ayran|lassi|bubble)/],
  ['pane', /\b(pane|pretzel|pan |bruschett|crostin|grissin|coperto|focaccia|pita)/],
];

// "Stinco alla birra", "Babà al rum": l'ingrediente non è il prodotto
const COOKED_IN = / (alla|al|allo|all'|alle|con la|con il|in pastella alla|nella|nel) (birra|vino|rum|whisky|cognac|porto|marsala|prosecco|champagne|caffe|cola|sake) /g;
const INGREDIENT = new Set(['bistecca', 'pollo', 'pesce', 'gamberi', 'formaggi', 'uovo', 'pane', 'cloche']);
const HOUSE = new Set(['pizza', 'piadina', 'burger', 'kebab']);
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
  // 1. la forma del prodotto, dal nome o dalla sezione
  for (const t of [name, sec]) { const k = first(STRONG, t); if (k) return k; }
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

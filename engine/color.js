// =====================================================================
// Colore del locale (info.color, es. "#1e5aa8") sopra il colore di accento
// del modello. Il colore si scurisce (o si schiarisce sui modelli scuri)
// finché il testo di quel colore si legge bene sullo sfondo del modello
// (contrasto 4,5:1, WCAG AA); il testo sopra il colore è bianco o nero,
// quello che si legge meglio.
// =====================================================================
const HEX = /^#([0-9a-f]{6})$/i;
export const colorOk = (c) => typeof c === 'string' && HEX.test(c.trim());
const rgb = (h) => { const n = parseInt(h.replace('#', ''), 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; };
const hex = (c) => `#${c.map((v) => Math.round(Math.max(0, Math.min(255, v))).toString(16).padStart(2, '0')).join('')}`;
const lum = (c) => {
  const [r, g, b] = c.map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; });
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
};
export const contrast = (a, b) => { const [x, y] = [lum(rgb(a)), lum(rgb(b))].sort((p, q) => q - p); return (x + 0.05) / (y + 0.05); };

/** { accent, onAccent } per lo sfondo del modello; null se il colore non è valido. */
export function brandColors(color, bg) {
  if (!colorOk(color)) return null;
  const base = rgb(color.trim().toLowerCase());
  const dark = lum(rgb(bg)) < 0.25;
  const target = dark ? [255, 255, 255] : [0, 0, 0];
  let c = base, out = hex(base);
  for (let i = 1; i <= 20 && contrast(out, bg) < 4.5; i++) {
    const t = i * 0.05;
    c = base.map((v, k) => v + (target[k] - v) * t);
    out = hex(c);
  }
  const onAccent = contrast(out, '#ffffff') >= contrast(out, '#111111') ? '#ffffff' : '#111111';
  return { accent: out, onAccent };
}

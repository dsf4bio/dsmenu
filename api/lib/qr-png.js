// QR code come immagine PNG (per le email: Gmail e Outlook non mostrano gli SVG).
// Nessuna dipendenza: matrice dal modulo qrcode.js, PNG in bianco e nero compresso con zlib.
import zlib from 'node:zlib';
import { qrMatrix } from './qrcode.js';

const CRC = new Int32Array(256).map((_, n) => {
  let c = n;
  for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
  return c;
});
function crc32(buf) {
  let c = -1;
  for (const b of buf) c = CRC[(c ^ b) & 0xff] ^ (c >>> 8);
  return (c ^ -1) >>> 0;
}
function chunk(type, data) {
  const len = Buffer.alloc(4); len.writeUInt32BE(data.length);
  const td = Buffer.concat([Buffer.from(type, 'ascii'), data]);
  const crc = Buffer.alloc(4); crc.writeUInt32BE(crc32(td));
  return Buffer.concat([len, td, crc]);
}

/** PNG del QR code di un testo: `scale` pixel per modulo, 4 moduli di margine bianco */
export function qrPng(text, scale = 8) {
  const m = qrMatrix(text);
  const n = m.length + 8;
  const size = n * scale;
  const row = 1 + size;                       // 1 byte di filtro + 1 byte per pixel (scala di grigi)
  const raw = Buffer.alloc(row * size, 255);
  for (let y = 0; y < size; y++) {
    raw[y * row] = 0;
    const my = Math.floor(y / scale) - 4;
    for (let x = 0; x < size; x++) {
      const mx = Math.floor(x / scale) - 4;
      if (my >= 0 && mx >= 0 && my < m.length && mx < m.length && m[my][mx]) raw[y * row + 1 + x] = 0;
    }
  }
  const ihdr = Buffer.alloc(13);
  ihdr.writeUInt32BE(size, 0); ihdr.writeUInt32BE(size, 4);
  ihdr[8] = 8; ihdr[9] = 0; ihdr[10] = 0; ihdr[11] = 0; ihdr[12] = 0;   // 8 bit, scala di grigi
  return Buffer.concat([Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]),
    chunk('IHDR', ihdr), chunk('IDAT', zlib.deflateSync(raw, { level: 9 })), chunk('IEND', Buffer.alloc(0))]);
}

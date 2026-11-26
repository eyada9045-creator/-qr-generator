/* Renders sample QR images for the guide pages using the site's own engine
   (easyqr/js/qrcodegen.js + easyqr/js/qr-core.js), so every code shown in a
   guide is a real code made by this generator.

   Usage: node .tools/make_qr.js jobs.json
   A job with "format": "svg" (the default) uses QRCore.toSVG, the same
   renderer as the SVG download button.
   A job with "format": "png" rasterises the module grid at a chosen number of
   pixels per module, which is how a small PNG download behaves when it is
   stretched on a poster. */
'use strict';
const fs = require('fs');
const path = require('path');
const zlib = require('zlib');

global.window = global;
global.self = global;
global.qrcode = require(path.join(__dirname, '..', 'easyqr', 'js', 'qrcodegen.js'));
require(path.join(__dirname, '..', 'easyqr', 'js', 'qr-core.js'));

/* ---------- a minimal greyscale PNG writer ---------- */
const CRC_TABLE = (() => {
  const table = new Int32Array(256);
  for (let n = 0; n < 256; n++) {
    let c = n;
    for (let k = 0; k < 8; k++) { c = (c & 1) ? (0xEDB88320 ^ (c >>> 1)) : (c >>> 1); }
    table[n] = c;
  }
  return table;
})();

function crc32(buffer) {
  let crc = -1;
  for (let i = 0; i < buffer.length; i++) { crc = CRC_TABLE[(crc ^ buffer[i]) & 0xFF] ^ (crc >>> 8); }
  return (crc ^ -1) >>> 0;
}

function chunk(type, data) {
  const length = Buffer.alloc(4);
  length.writeUInt32BE(data.length, 0);
  const body = Buffer.concat([Buffer.from(type, 'ascii'), data]);
  const crc = Buffer.alloc(4);
  crc.writeUInt32BE(crc32(body), 0);
  return Buffer.concat([length, body, crc]);
}

function writePNG(matrix, scale, quiet, dark, light) {
  const n = matrix.length;
  const size = (n + quiet * 2) * scale;
  const darkByte = parseInt(dark.slice(1, 3), 16);
  const lightByte = parseInt(light.slice(1, 3), 16);
  const rows = [];
  for (let y = 0; y < size; y++) {
    const row = Buffer.alloc(size + 1, lightByte);
    row[0] = 0; // filter: none
    const my = Math.floor(y / scale) - quiet;
    for (let x = 0; x < size; x++) {
      const mx = Math.floor(x / scale) - quiet;
      if (my >= 0 && mx >= 0 && my < n && mx < n && matrix[my][mx]) { row[x + 1] = darkByte; }
    }
    rows.push(row);
  }
  const header = Buffer.alloc(13);
  header.writeUInt32BE(size, 0);
  header.writeUInt32BE(size, 4);
  header[8] = 8;   // bit depth
  header[9] = 0;   // greyscale
  header[10] = 0;
  header[11] = 0;
  header[12] = 0;
  return Buffer.concat([
    Buffer.from([0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A]),
    chunk('IHDR', header),
    chunk('IDAT', zlib.deflateSync(Buffer.concat(rows), { level: 9 })),
    chunk('IEND', Buffer.alloc(0))
  ]);
}

function matrixFor(text, ecc) {
  const code = global.qrcode(0, ecc || 'M');
  code.addData(text);
  code.make();
  const n = code.getModuleCount();
  const matrix = [];
  for (let r = 0; r < n; r++) {
    const row = [];
    for (let c = 0; c < n; c++) { row.push(code.isDark(r, c)); }
    matrix.push(row);
  }
  return matrix;
}

/* ---------- jobs ---------- */
const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
let made = 0;
for (const job of jobs) {
  const target = path.join(__dirname, '..', job.out);
  fs.mkdirSync(path.dirname(target), { recursive: true });

  if (job.format === 'png') {
    const matrix = matrixFor(job.text, job.ecc || 'M');
    const png = writePNG(matrix, job.scale || 4, 4, job.fg || '#000000', job.bg || '#ffffff');
    fs.writeFileSync(target, png);
    console.log(`${job.out}  ${(png.length / 1024).toFixed(1)} KB  png ${job.scale || 4}px/module`);
  } else {
    const result = global.QRCore.toSVG(job.px || 600, job.text, {
      fg: job.fg || '#111827',
      bg: job.bg || '#ffffff',
      dot: job.dot || 'square',
      corner: job.corner || 'square'
    });
    if (!result || !result.svg) {
      console.error('could not encode: ' + job.out);
      process.exit(1);
    }
    fs.writeFileSync(target, result.svg + '\n');
    console.log(`${job.out}  ${(result.svg.length / 1024).toFixed(1)} KB  ${job.text.slice(0, 46)}`);
  }
  made += 1;
}
console.log(`made ${made} images`);

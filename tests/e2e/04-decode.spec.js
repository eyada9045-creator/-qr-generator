/* The strongest check that the PNG export is a usable QR code: download it,
   decode it in Node with jsQR, and compare the decoded text with what was typed.
   Includes an Arabic case, where the text has to survive UTF-8 encoding and the
   right-to-left layout. */
const fs = require('fs');
const { test, expect } = require('@playwright/test');
const jsQR = require('jsqr');
const { PNG } = require('pngjs');
const { downloadFrom } = require('../helpers/page-utils');
const { DECODE_TEXT_EN, DECODE_TEXT_AR } = require('../helpers/fixtures');

function decodePngFile(file) {
  const png = PNG.sync.read(fs.readFileSync(file));
  const result = jsQR(new Uint8ClampedArray(png.data), png.width, png.height, {
    inversionAttempts: 'attemptBoth',
  });
  return result ? result.data : null;
}

const CASES = [
  { name: 'English text', path: '/text-qr-code-generator', text: DECODE_TEXT_EN },
  { name: 'Arabic text', path: '/ar/text-qr-code', text: DECODE_TEXT_AR },
];

for (const testCase of CASES) {
  test(`downloaded PNG decodes back to the typed text: ${testCase.name}`, async ({ page, isMobile }) => {
    test.skip(isMobile, 'decoding runs once, in the desktop project');

    await page.goto(testCase.path);
    await page.locator('#f-text-text').fill(testCase.text);

    const download = await downloadFrom(page, '#dl-png');
    expect(download.size, 'PNG download should not be empty').toBeGreaterThan(1000);

    const decoded = decodePngFile(download.file);
    expect(decoded, 'jsQR could not decode the downloaded PNG').not.toBeNull();
    expect(decoded).toBe(testCase.text);
  });
}

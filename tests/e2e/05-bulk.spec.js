/* The bulk page turns a list of lines into one ZIP of PNG files. Three real
   lines plus a blank line should give three codes, not four failures.

   The archive also carries a small codes.txt listing, so the check counts the
   PNG entries and only allows that text file next to them. */
const fs = require('fs');
const { test, expect } = require('@playwright/test');
const { downloadFrom } = require('../helpers/page-utils');
const { zipEntryNames } = require('../helpers/zip');

const LINES = 'https://example.com/menu?table=1\nhttps://example.com/menu?table=2\n\nhttps://example.com/menu?table=3';

const CASES = [
  { name: 'English', path: '/bulk-qr-code-generator' },
  { name: 'Arabic', path: '/ar/bulk-qr-code' },
];

for (const testCase of CASES) {
  test(`bulk page (${testCase.name}): three lines and a blank line give a ZIP with three PNGs`, async ({ page }) => {
    await page.goto(testCase.path);

    await page.locator('#bulk-input').fill(LINES);
    await expect(page.locator('#bulk-download')).toBeEnabled();

    const download = await downloadFrom(page, '#bulk-download');
    expect(download.size, 'ZIP download should not be empty').toBeGreaterThan(1000);
    expect(download.name).toMatch(/\.zip$/i);

    const entries = zipEntryNames(fs.readFileSync(download.file));
    const pngs = entries.filter((name) => /\.png$/i.test(name));
    const extras = entries.filter((name) => !/\.png$/i.test(name));

    expect(pngs.length, `ZIP PNGs: ${entries.join(', ')}`).toBe(3);
    expect(
      extras.filter((name) => !/\.txt$/i.test(name)),
      `unexpected extra ZIP entries: ${entries.join(', ')}`,
    ).toEqual([]);
  });
}

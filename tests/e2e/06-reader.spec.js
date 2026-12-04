/* The reader works from an uploaded image: there is no camera mode. */
const path = require('path');
const { test, expect } = require('@playwright/test');
const { READER_TEXT } = require('../helpers/fixtures');

const PNG_PATH = path.join(__dirname, '..', 'helpers', 'reader-qr.png');

test.describe('QR reader - image upload only', () => {
  test('decodes an uploaded image and copies the result', async ({ page, context }) => {
    await context.grantPermissions(['clipboard-read', 'clipboard-write']);
    await page.goto('/');
    const reader = page.locator('#reader');
    await reader.scrollIntoViewIfNeeded();
    await expect(reader).toContainText('No camera access is requested');
    await page.locator('#reader-file').setInputFiles(PNG_PATH);
    await expect(page.locator('#reader-text')).toHaveValue(READER_TEXT);
    await page.locator('#reader-copy').click();
    await expect(page.locator('#reader-status')).toContainText('Result copied.');
  });

  test('asks for no camera access and shows no camera controls', async ({ page }) => {
    await page.addInitScript(() => {
      window.__cameraCalls = 0;
      if (navigator.mediaDevices) {
        navigator.mediaDevices.getUserMedia = function () {
          window.__cameraCalls += 1;
          return Promise.reject(new Error('no camera expected'));
        };
      }
    });
    await page.goto('/');
    await expect(page.locator('#reader-start')).toHaveCount(0);
    await expect(page.locator('#reader-stop')).toHaveCount(0);
    await expect(page.locator('#reader video')).toHaveCount(0);
    await page.locator('#reader-file').setInputFiles(PNG_PATH);
    await expect(page.locator('#reader-text')).toHaveValue(READER_TEXT);
    expect(await page.evaluate(() => window.__cameraCalls)).toBe(0);
  });

  test('rejects a file that is not an image', async ({ page }) => {
    const fs = require('fs');
    const os = require('os');
    const file = path.join(os.tmpdir(), 'reader-notes-' + Date.now() + '.txt');
    fs.writeFileSync(file, 'this is not a picture');
    try {
      await page.goto('/');
      await page.locator('#reader-file').setInputFiles(file);
      await expect(page.locator('#reader-status')).toContainText('Please choose an image file');
    } finally {
      fs.unlinkSync(file);
    }
  });
});

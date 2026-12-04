/* Every code is drawn with the standard square module: the non-square style
   pickers are gone, so no page offers a dot or corner shape. */
const { test, expect } = require('@playwright/test');

test.describe('QR module style', () => {
  for (const path of ['/', '/wifi-qr-code-generator', '/ar/']) {
    test('offers no dot or corner style pickers on ' + path, async ({ page }) => {
      await page.goto(path);
      await expect(page.locator('#dot-picker')).toHaveCount(0);
      await expect(page.locator('#corner-picker')).toHaveCount(0);
    });
  }

  test('still shows the live preview and the colour presets', async ({ page }) => {
    await page.goto('/');
    await expect(page.locator('#qr-canvas')).toBeVisible();
    await expect(page.locator('#presets button').first()).toBeVisible();
  });
});

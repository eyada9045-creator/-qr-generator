/* The two home pages, the language switch, the theme toggle, and the promise
   that a phone never has to scroll sideways. */
const { test, expect } = require('@playwright/test');

test('English home page renders', async ({ page }) => {
  await page.goto('/');

  await expect(page).toHaveTitle(/.+/);
  await expect(page.locator('h1').first()).toBeVisible();
  await expect(page.locator('h1').first()).not.toBeEmpty();
  await expect(page.locator('#lang-toggle')).toBeVisible();
  await expect(page.locator('#qr-canvas')).toBeVisible();
});

test('Arabic home page renders right-to-left', async ({ page }) => {
  await page.goto('/ar/');

  await expect(page.locator('html')).toHaveAttribute('lang', 'ar');
  await expect(page.locator('html')).toHaveAttribute('dir', 'rtl');
  await expect(page).toHaveTitle(/.+/);
  await expect(page.locator('h1').first()).toBeVisible();
});

test('language switch moves between / and /ar/', async ({ page }) => {
  await page.goto('/');

  await page.click('#lang-toggle');
  await page.waitForURL(/\/ar\/$/);
  await expect(page.locator('html')).toHaveAttribute('lang', 'ar');

  await page.click('#lang-toggle');
  await page.waitForURL(/\/$/);
  await expect(page.locator('html')).toHaveAttribute('lang', 'en');
});

test('theme toggle switches and remembers the choice', async ({ page }) => {
  await page.goto('/');

  const toggle = page.locator('#theme-toggle');
  await expect(toggle).toBeVisible();

  const before = await page.locator('html').getAttribute('data-theme');
  await toggle.click();

  const after = await page.locator('html').getAttribute('data-theme');
  expect(after, 'data-theme should flip to dark or light').toMatch(/^(dark|light)$/);
  expect(after).not.toBe(before);

  const stored = await page.evaluate(() => window.localStorage.getItem('qrgen-theme'));
  expect(stored).toBe(after);

  await page.reload();
  await expect(page.locator('html')).toHaveAttribute('data-theme', after);
});

test('no horizontal scroll', async ({ page }) => {
  for (const path of ['/', '/ar/']) {
    await page.goto(path);
    await page.waitForLoadState('networkidle').catch(() => {});

    const overflow = await page.evaluate(() => ({
      scrollWidth: document.documentElement.scrollWidth,
      clientWidth: document.documentElement.clientWidth,
    }));

    expect(
      overflow.scrollWidth,
      `${path} is ${overflow.scrollWidth}px wide but the viewport is ${overflow.clientWidth}px`,
    ).toBeLessThanOrEqual(overflow.clientWidth + 1);
  }
});

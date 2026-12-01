/* Cookie banner and Google consent.

   A first-time visitor sees the banner, the consent defaults are denied, Reject
   keeps Google Tag Manager off the page, and Accept is the only way it may load.
   Every Playwright browser context starts with empty storage, so each test sees
   the first-visit state. */
const { test, expect } = require('@playwright/test');

async function consentDefaults(page) {
  return page.evaluate(() => {
    const entries = (window.dataLayer || []).map((entry) => ({
      type: entry[0],
      command: entry[1],
      payload: entry[2] ? JSON.parse(JSON.stringify(entry[2])) : null,
    }));
    return entries.filter((entry) => entry.type === 'consent' && entry.command === 'default');
  });
}

async function consentUpdates(page) {
  return page.evaluate(() => {
    const entries = (window.dataLayer || []).map((entry) => ({
      type: entry[0],
      command: entry[1],
      payload: entry[2] ? JSON.parse(JSON.stringify(entry[2])) : null,
    }));
    return entries.filter((entry) => entry.type === 'consent' && entry.command === 'update');
  });
}

function trackGtm(page) {
  const requests = [];
  page.on('request', (request) => {
    if (/googletagmanager\.com/i.test(request.url())) requests.push(request.url());
  });
  return requests;
}

test('first visit shows the banner and consent defaults to denied', async ({ page }) => {
  await page.goto('/');

  const banner = page.locator('.cookie-banner');
  await expect(banner).toBeVisible();
  await expect(banner).toHaveAttribute('role', 'dialog');

  const defaults = await consentDefaults(page);
  expect(defaults.length, 'a consent default should be queued').toBeGreaterThan(0);
  expect(defaults[0].payload.ad_storage).toBe('denied');
  expect(defaults[0].payload.analytics_storage).toBe('denied');
  expect(defaults[0].payload.ad_personalization).toBe('denied');
  expect(defaults[0].payload.ad_user_data).toBe('denied');

  const stored = await page.evaluate(() => window.localStorage.getItem('qrgen-cookie-choice'));
  expect(stored, 'nothing is stored before the visitor chooses').toBeNull();
});

test('Reject hides the banner and loads no Google Tag Manager script', async ({ page }) => {
  const gtmRequests = trackGtm(page);

  await page.goto('/');
  await page.locator('.cookie-decline').click();

  await expect(page.locator('.cookie-banner')).toBeHidden();
  expect(await page.evaluate(() => window.localStorage.getItem('qrgen-cookie-choice'))).toBe('declined');

  await page.waitForTimeout(2000);
  expect(gtmRequests, `GTM requests after Reject: ${gtmRequests.join(', ')}`).toEqual([]);

  const updates = await consentUpdates(page);
  expect(updates.length, 'Reject still sends a consent update').toBeGreaterThan(0);
  expect(updates[0].payload.ad_storage).toBe('denied');
});

test('Accept updates consent and loads the Google Tag Manager script', async ({ page }) => {
  const allThirdParty = [];
  page.on('request', (request) => {
    const url = request.url();
    if (!url.startsWith('https://qr-generator-5ti.pages.dev')) allThirdParty.push(url);
  });
  const gtmRequests = trackGtm(page);

  await page.goto('/');
  await page.locator('.cookie-accept').click();

  await expect(page.locator('.cookie-banner')).toBeHidden();
  expect(await page.evaluate(() => window.localStorage.getItem('qrgen-cookie-choice'))).toBe('accepted');

  const updates = await consentUpdates(page);
  expect(updates.length, 'Accept should send a consent update').toBeGreaterThan(0);
  expect(updates[0].payload.ad_storage).toBe('granted');

  await expect
    .poll(() => gtmRequests.length, {
      timeout: 10_000,
      message:
        'No googletagmanager.com request after Accept: the site records consent but loads no Google Tag Manager container. ' +
        `Third-party requests seen: ${allThirdParty.join(', ') || 'none'}`,
    })
    .toBeGreaterThan(0);
});

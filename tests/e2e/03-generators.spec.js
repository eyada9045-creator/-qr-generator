/* Five generators, in English and Arabic: fill the form, check the live preview
   is a real QR code, then download PNG, SVG and PDF and make sure every file has
   content in it. */
const { test, expect } = require('@playwright/test');
const { waitForQrOnCanvas, downloadFrom } = require('../helpers/page-utils');

const GENERATORS = [
  {
    name: 'URL',
    en: '/url-qr-code-generator',
    ar: '/ar/url-qr-code',
    fields: {
      en: { '#f-url-url': 'https://example.com/smoke-test' },
      ar: { '#f-url-url': 'https://example.com/اختبار' },
    },
  },
  {
    name: 'Text',
    en: '/text-qr-code-generator',
    ar: '/ar/text-qr-code',
    fields: {
      en: { '#f-text-text': 'Smoke test 2026' },
      ar: { '#f-text-text': 'اختبار سريع 2026' },
    },
  },
  {
    name: 'WiFi',
    en: '/wifi-qr-code-generator',
    ar: '/ar/wifi-qr-code',
    fields: {
      en: { '#f-wifi-ssid': 'CafeGuest', '#f-wifi-password': 'flatwhite24' },
      ar: { '#f-wifi-ssid': 'شبكة_المقهى', '#f-wifi-password': 'قهوة2026' },
    },
  },
  {
    name: 'WhatsApp',
    en: '/whatsapp-qr-code-generator',
    ar: '/ar/whatsapp-qr-code',
    fields: {
      en: { '#f-whatsapp-number': '971501234567', '#f-whatsapp-message': 'Hi, a table for four' },
      ar: { '#f-whatsapp-number': '971501234567', '#f-whatsapp-message': 'مرحبًا، طاولة لأربعة' },
    },
  },
  {
    name: 'vCard',
    en: '/vcard-qr-code-generator',
    ar: '/ar/vcard-qr-code',
    fields: {
      en: {
        '#f-vcard-first': 'Alex',
        '#f-vcard-last': 'Morgan',
        '#f-vcard-email': 'alex@example.com',
        '#f-vcard-phone': '+971501234567',
      },
      ar: {
        '#f-vcard-first': 'أحمد',
        '#f-vcard-last': 'محمد',
        '#f-vcard-email': 'ahmed@example.com',
        '#f-vcard-phone': '+971501234567',
      },
    },
  },
];

const DOWNLOADS = [
  { label: 'PNG', selector: '#dl-png', extension: '.png', minBytes: 1000 },
  { label: 'SVG', selector: '#dl-svg', extension: '.svg', minBytes: 500 },
  { label: 'PDF', selector: '#dl-pdf', extension: '.pdf', minBytes: 1000 },
];

for (const generator of GENERATORS) {
  for (const lang of ['en', 'ar']) {
    test(`${generator.name} generator (${lang}): renders a code and downloads PNG, SVG and PDF`, async ({ page }) => {
      await page.goto(generator[lang]);

      for (const [selector, value] of Object.entries(generator.fields[lang])) {
        const field = page.locator(selector);
        await expect(field, `${selector} should be on the page`).toBeVisible();
        await field.fill(value);
      }

      await waitForQrOnCanvas(page);

      for (const download of DOWNLOADS) {
        const button = page.locator(download.selector);
        await expect(button).toBeEnabled();
        const result = await downloadFrom(page, download.selector);

        expect(result.name, `${download.label} file name`).toMatch(new RegExp(`\\${download.extension}$`, 'i'));
        expect(result.size, `${download.label} download should not be empty`).toBeGreaterThan(download.minBytes);
      }
    });
  }
}

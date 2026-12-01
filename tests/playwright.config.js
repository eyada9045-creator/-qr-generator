// @ts-check
/* Playwright configuration for the live-site smoke tests.
   The tests run against the deployed site, never against a local build, so the
   same suite checks what visitors actually get after Cloudflare Pages deploys. */
const { defineConfig, devices } = require('@playwright/test');

const BASE_URL = process.env.SITE_URL || 'https://qr-generator-5ti.pages.dev';

module.exports = defineConfig({
  testDir: './e2e',
  timeout: 60_000,
  expect: { timeout: 10_000 },
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 1 : 0,
  workers: process.env.CI ? 3 : 4,
  reporter: [
    ['list'],
    ['html', { outputFolder: 'playwright-report', open: 'never' }],
  ],
  outputDir: 'test-results',
  globalSetup: require.resolve('./global-setup'),
  use: {
    baseURL: BASE_URL,
    trace: 'retain-on-failure',
    screenshot: 'only-on-failure',
    video: 'off',
    locale: 'en-US',
  },
  projects: [
    {
      name: 'desktop-chromium',
      use: { ...devices['Desktop Chrome'] },
    },
    {
      name: 'android-pixel7',
      use: { ...devices['Pixel 7'] },
    },
  ],
});

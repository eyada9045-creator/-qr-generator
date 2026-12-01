/* The in-browser QR reader, driven by a fake camera.

   Chromium is started with a fake video device whose "camera feed" is a short
   Y4M clip of a known QR code, built in global setup (with ffmpeg when it is
   available). Camera permission is granted, so the test only has to press
   "Start camera" and wait for the decoded text. */
const { test, expect } = require('@playwright/test');
const { fakeCameraVideoPath } = require('../helpers/fake-camera');
const { READER_TEXT } = require('../helpers/fixtures');

// Top-level, because launch options cannot be set inside a describe group.
test.use({
  launchOptions: {
    args: [
      '--use-fake-device-for-media-stream',
      '--use-fake-ui-for-media-stream',
      `--use-file-for-fake-video-capture=${fakeCameraVideoPath}`,
    ],
  },
  permissions: ['camera'],
});

test('reader decodes the QR code shown to the camera', async ({ page, isMobile }) => {
  test.skip(isMobile, 'the fake camera device only makes sense in the desktop project');

  await page.goto('/');

  const startButton = page.locator('#reader-start');
  await startButton.scrollIntoViewIfNeeded();
  await startButton.click();

  // The reader shows the result instead of leaving it in the status line.
  await expect(page.locator('#reader-text')).toHaveValue(READER_TEXT, { timeout: 30_000 });
  await expect(page.locator('#reader-result')).toBeVisible();
});

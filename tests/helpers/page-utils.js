/* Small helpers shared by the specs: reading the QR canvas and reading the
   size of a downloaded file. */
const fs = require('fs');

/* How much of the preview canvas is actually dark? A rendered QR code covers
   roughly a third of it; a blank canvas is either all white or all one colour. */
async function qrCanvasStats(page) {
  return page.evaluate(() => {
    const canvas = document.getElementById('qr-canvas');
    if (!canvas) return null;
    const context = canvas.getContext('2d');
    const { data } = context.getImageData(0, 0, canvas.width, canvas.height);
    let dark = 0;
    let light = 0;
    for (let i = 0; i < data.length; i += 4) {
      const value = (data[i] + data[i + 1] + data[i + 2]) / 3;
      if (value < 128) dark += 1;
      else light += 1;
    }
    return { width: canvas.width, height: canvas.height, dark, light };
  });
}

/* Waits until the preview canvas holds a real QR pattern rather than a blank
   square, then checks the dark coverage looks like a code. */
async function waitForQrOnCanvas(page) {
  const stats = await page
    .waitForFunction(
      () => {
        const canvas = document.getElementById('qr-canvas');
        if (!canvas || !canvas.width) return null;
        const context = canvas.getContext('2d');
        const { data } = context.getImageData(0, 0, canvas.width, canvas.height);
        let dark = 0;
        for (let i = 0; i < data.length; i += 4) {
          if ((data[i] + data[i + 1] + data[i + 2]) / 3 < 128) dark += 1;
        }
        return dark > 1000 ? { dark, total: data.length / 4 } : null;
      },
      undefined,
      { timeout: 15_000 },
    )
    .then((handle) => handle.jsonValue());

  const coverage = stats.dark / stats.total;
  if (coverage < 0.08 || coverage > 0.75) {
    throw new Error(`QR canvas does not look like a code (dark coverage ${(coverage * 100).toFixed(1)}%)`);
  }
  return stats;
}

/* Clicks a download button and returns the saved file's name and size. */
async function downloadFrom(page, selector) {
  const [download] = await Promise.all([
    page.waitForEvent('download', { timeout: 30_000 }),
    page.click(selector),
  ]);
  const file = await download.path();
  const size = file ? fs.statSync(file).size : 0;
  return { file, name: download.suggestedFilename(), size };
}

module.exports = { qrCanvasStats, waitForQrOnCanvas, downloadFrom };

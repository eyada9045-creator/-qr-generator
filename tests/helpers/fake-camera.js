/* Builds the Y4M video that Chromium's fake camera plays during the reader test.

   Chromium can be told to use a file instead of a webcam
   (--use-file-for-fake-video-capture), but the file has to be raw Y4M. We make a
   PNG of a QR code with the `qrcode` package, then turn it into a short looping
   video: ffmpeg is used when it is installed (it is on the GitHub runners), and
   a small pure-Node Y4M writer is used as a fallback so the suite also runs on
   machines without ffmpeg. */
const fs = require('fs');
const path = require('path');
const { spawnSync } = require('child_process');
const QRCode = require('qrcode');
const { PNG } = require('pngjs');

const FRAME_WIDTH = 640;
const FRAME_HEIGHT = 480;
const QR_SIZE = 480;
const FPS = 10;
const SECONDS = 2;

const cacheDir = path.join(__dirname, '..', '.cache');
const fakeCameraVideoPath = path.join(cacheDir, 'qr-camera.y4m');

async function buildFakeCameraVideo(text) {
  fs.mkdirSync(cacheDir, { recursive: true });

  const png = await QRCode.toBuffer(text, {
    type: 'png',
    width: QR_SIZE,
    margin: 2,
    errorCorrectionLevel: 'M',
    color: { dark: '#000000ff', light: '#ffffffff' },
  });

  if (renderWithFfmpeg(png)) {
    return fakeCameraVideoPath;
  }
  writeY4M(png);
  return fakeCameraVideoPath;
}

function renderWithFfmpeg(pngBuffer) {
  const pngPath = path.join(cacheDir, 'qr-camera.png');
  fs.writeFileSync(pngPath, pngBuffer);
  const offsetX = Math.round((FRAME_WIDTH - QR_SIZE) / 2);
  const result = spawnSync(
    'ffmpeg',
    [
      '-y',
      '-loop', '1',
      '-i', pngPath,
      '-vf', `scale=${QR_SIZE}:${QR_SIZE},pad=${FRAME_WIDTH}:${FRAME_HEIGHT}:${offsetX}:0:white`,
      '-t', String(SECONDS),
      '-r', String(FPS),
      '-pix_fmt', 'yuv420p',
      '-f', 'yuv4mpegpipe',
      fakeCameraVideoPath,
    ],
    { stdio: 'ignore' },
  );

  const ok =
    !result.error &&
    result.status === 0 &&
    fs.existsSync(fakeCameraVideoPath) &&
    fs.statSync(fakeCameraVideoPath).size > 1000;

  if (!ok) {
    console.warn('[fake-camera] ffmpeg not usable, writing the Y4M video directly.');
  }
  return ok;
}

/* Pure-Node fallback: draw the QR on a white 640x480 canvas, convert to I420 and
   write the Y4M container with the same frame repeated. */
function writeY4M(pngBuffer) {
  const qr = PNG.sync.read(pngBuffer);
  const rgba = Buffer.alloc(FRAME_WIDTH * FRAME_HEIGHT * 4, 0xff);
  const offsetX = Math.round((FRAME_WIDTH - qr.width) / 2);

  for (let y = 0; y < qr.height; y += 1) {
    for (let x = 0; x < qr.width; x += 1) {
      const src = (y * qr.width + x) * 4;
      const dst = (y * FRAME_WIDTH + x + offsetX) * 4;
      rgba[dst] = qr.data[src];
      rgba[dst + 1] = qr.data[src + 1];
      rgba[dst + 2] = qr.data[src + 2];
      rgba[dst + 3] = 0xff;
    }
  }

  const frame = toI420(rgba);
  const header = `YUV4MPEG2 W${FRAME_WIDTH} H${FRAME_HEIGHT} F${FPS}:1 Ip A1:1 C420jpeg\n`;
  const chunks = [Buffer.from(header, 'ascii')];
  for (let i = 0; i < FPS * SECONDS; i += 1) {
    chunks.push(Buffer.from('FRAME\n', 'ascii'));
    chunks.push(frame);
  }
  fs.writeFileSync(fakeCameraVideoPath, Buffer.concat(chunks));
}

function toI420(rgba) {
  const yPlane = Buffer.alloc(FRAME_WIDTH * FRAME_HEIGHT);
  const uPlane = Buffer.alloc((FRAME_WIDTH / 2) * (FRAME_HEIGHT / 2));
  const vPlane = Buffer.alloc((FRAME_WIDTH / 2) * (FRAME_HEIGHT / 2));

  const at = (x, y) => (y * FRAME_WIDTH + x) * 4;
  const clamp = (n) => Math.max(0, Math.min(255, Math.round(n)));

  for (let y = 0; y < FRAME_HEIGHT; y += 1) {
    for (let x = 0; x < FRAME_WIDTH; x += 1) {
      const i = at(x, y);
      const r = rgba[i];
      const g = rgba[i + 1];
      const b = rgba[i + 2];
      yPlane[y * FRAME_WIDTH + x] = clamp(0.299 * r + 0.587 * g + 0.114 * b);
    }
  }

  for (let y = 0; y < FRAME_HEIGHT; y += 2) {
    for (let x = 0; x < FRAME_WIDTH; x += 2) {
      let r = 0;
      let g = 0;
      let b = 0;
      for (const [dx, dy] of [[0, 0], [1, 0], [0, 1], [1, 1]]) {
        const i = at(x + dx, y + dy);
        r += rgba[i];
        g += rgba[i + 1];
        b += rgba[i + 2];
      }
      r /= 4;
      g /= 4;
      b /= 4;
      const j = (y / 2) * (FRAME_WIDTH / 2) + x / 2;
      uPlane[j] = clamp(-0.169 * r - 0.331 * g + 0.5 * b + 128);
      vPlane[j] = clamp(0.5 * r - 0.419 * g - 0.081 * b + 128);
    }
  }

  return Buffer.concat([yPlane, uPlane, vPlane]);
}

module.exports = { buildFakeCameraVideo, fakeCameraVideoPath };

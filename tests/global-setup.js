/* Runs once before the suite: creates the fake camera video the reader test
   feeds to Chromium. */
const { buildFakeCameraVideo } = require('./helpers/fake-camera');

module.exports = async () => {
  const file = await buildFakeCameraVideo();
  console.log(`[global-setup] fake camera video ready: ${file}`);
};

/* Runs once before the suite: creates the fake camera video the reader test
   feeds to Chromium. */
const { buildFakeCameraVideo } = require('./helpers/fake-camera');
const { READER_TEXT } = require('./helpers/fixtures');

module.exports = async () => {
  const file = await buildFakeCameraVideo(READER_TEXT);
  console.log(`[global-setup] fake camera video ready: ${file}`);
};

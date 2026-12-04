/* Shared values used by more than one spec. */

// The text encoded in helpers/reader-qr.png, the image uploaded to the reader.
const READER_TEXT = 'https://example.com/reader-smoke-test';

// Text used for the PNG decode check (ASCII and Arabic).
const DECODE_TEXT_EN = 'QR smoke test 2026 - hello from the pipeline';
const DECODE_TEXT_AR = 'مرحبا بالعالم! رمز QR عربي 2026';

module.exports = { READER_TEXT, DECODE_TEXT_EN, DECODE_TEXT_AR };

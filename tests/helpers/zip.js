/* Reads the file names out of a ZIP archive's central directory.
   Enough to count the PNGs in the bulk download without pulling in a ZIP
   library just for a smoke test. */
function zipEntryNames(buffer) {
  let endOfCentralDirectory = -1;
  for (let i = buffer.length - 22; i >= 0; i -= 1) {
    if (buffer.readUInt32LE(i) === 0x06054b50) {
      endOfCentralDirectory = i;
      break;
    }
  }
  if (endOfCentralDirectory < 0) {
    throw new Error('Downloaded file is not a ZIP archive');
  }

  const totalEntries = buffer.readUInt16LE(endOfCentralDirectory + 10);
  let cursor = buffer.readUInt32LE(endOfCentralDirectory + 16);
  const names = [];

  for (let i = 0; i < totalEntries; i += 1) {
    if (buffer.readUInt32LE(cursor) !== 0x02014b50) {
      throw new Error('Damaged ZIP central directory');
    }
    const nameLength = buffer.readUInt16LE(cursor + 28);
    const extraLength = buffer.readUInt16LE(cursor + 30);
    const commentLength = buffer.readUInt16LE(cursor + 32);
    names.push(buffer.toString('utf8', cursor + 46, cursor + 46 + nameLength));
    cursor += 46 + nameLength + extraLength + commentLength;
  }

  return names;
}

module.exports = { zipEntryNames };

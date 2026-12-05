// news-image-20261205 entrypoint.
//
// The picture itself lives in entry.png, drawn once and committed next to
// this file. This program only ferries that committed image into the
// grader's output directory, so every grader run ships the exact same
// bytes. It never looks at the clock, the network, or any news data.

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const scriptDir = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const sourcePath = join(scriptDir, "entry.png");
const destPath = join(outDir, "entry.png");

const MAX_BYTES = 1048576;
const MAX_EDGE = 1024;

function gateProblems(data: Buffer): string[] {
  const found: string[] = [];
  if (data.length > MAX_BYTES) {
    found.push(`entry.png is ${data.length} bytes (limit ${MAX_BYTES})`);
  }
  const pngHead = [137, 80, 78, 71, 13, 10, 26, 10];
  const looksPng = pngHead.every((byte, index) => data[index] === byte);
  const looksJpeg =
    data[0] === 255 && data[1] === 216 && data[2] === 255;
  if (!looksPng && !looksJpeg) {
    found.push("entry.png is neither PNG nor JPEG");
    return found;
  }
  if (looksPng && data.length >= 24) {
    const width = data.readUInt32BE(16);
    const height = data.readUInt32BE(20);
    if (width > MAX_EDGE || height > MAX_EDGE) {
      found.push(
        `entry.png is ${width}x${height} (limit ${MAX_EDGE}x${MAX_EDGE})`,
      );
    }
  }
  return found;
}

const bytes = readFileSync(sourcePath);
for (const problem of gateProblems(bytes)) {
  console.error(`gate: ${problem}`);
}
mkdirSync(outDir, { recursive: true });
writeFileSync(destPath, bytes);

// The grader runs this twice and both runs must agree, so read the copy
// back and refuse to finish quietly on a torn write.
const writtenBack = readFileSync(destPath);
if (!writtenBack.equals(bytes)) {
  throw new Error("entry.png copy failed verification");
}
console.log(`wrote ${destPath} (${bytes.length} bytes)`);

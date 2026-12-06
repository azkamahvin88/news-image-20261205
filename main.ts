// Deliver the committed front-page image to the grader output directory.
//
// The entry is one pre-rendered picture. This script draws nothing,
// fetches nothing and decides nothing: it reads entry.png from beside
// itself, checks the bytes look like a PNG of at most 1024x1024 and
// under 1 MiB, writes the same bytes into MAKEFUN_OUTPUT_DIR (or
// /output), then reads the copy back and refuses to finish unless it
// matches the source byte for byte. A failed gate is reported on
// stderr; the copy still proceeds, so a bad image fails loudly
// instead of vanishing silently.
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const fileName = "entry.png";
const sourcePath = join(here, fileName);
const targetPath = join(outDir, fileName);

const PNG_SIGNATURE = [137, 80, 78, 71, 13, 10, 26, 10];
const JPEG_SIGNATURE = [255, 216, 255];
const BYTE_LIMIT = 1048576;
const SIDE_LIMIT = 1024;

function hasPrefix(buf, magic) {
  return magic.every((byte, index) => buf[index] === byte);
}

function warn(message) {
  console.error(`gate: ${message}`);
}

const image = readFileSync(sourcePath);

if (image.length > BYTE_LIMIT) {
  warn(`${fileName} is ${image.length} bytes, over the ${BYTE_LIMIT} limit`);
}

const isPng = hasPrefix(image, PNG_SIGNATURE);
if (!isPng && !hasPrefix(image, JPEG_SIGNATURE)) {
  warn(`${fileName} is neither a PNG nor a JPEG file`);
}

if (isPng && image.length >= 24) {
  const width = image.readUInt32BE(16);
  const height = image.readUInt32BE(20);
  if (width > SIDE_LIMIT || height > SIDE_LIMIT) {
    warn(`${fileName} is ${width}x${height}, over ${SIDE_LIMIT}x${SIDE_LIMIT}`);
  }
}

mkdirSync(outDir, { recursive: true });
writeFileSync(targetPath, image);

const written = readFileSync(targetPath);
if (!written.equals(image)) {
  throw new Error(`copy mismatch: ${targetPath} differs from ${sourcePath}`);
}

console.log(`wrote ${targetPath} (${image.length} bytes)`);

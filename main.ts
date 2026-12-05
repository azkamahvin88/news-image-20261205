// Copy the committed front-page image into the grader output directory.
//
// The entry is a single pre-rendered picture: this script does not draw,
// fetch, or decide anything. It only moves entry.png (which sits next to
// this file) into MAKEFUN_OUTPUT_DIR (or /output), so that repeated runs
// of the entry produce byte-identical output. A few sanity gates run on
// the bytes first; a gate failure is reported on stderr and the copy
// still proceeds, so a bad image fails loudly instead of vanishing.
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const name = "entry.png";
const from = join(here, name);
const to = join(outDir, name);

const bytes = readFileSync(from);

const PNG_MAGIC = [137, 80, 78, 71, 13, 10, 26, 10];
const JPG_MAGIC = [255, 216, 255];
const ONE_MIB = 1048576;
const MAX_SIDE = 1024;

function startsWith(buf, magic) {
  return magic.every((b, i) => buf[i] === b);
}

if (bytes.length > ONE_MIB) {
  console.error(
    `gate: ${name} is ${bytes.length} bytes, over the ${ONE_MIB} byte limit`,
  );
}

let isPng = false;
if (startsWith(bytes, PNG_MAGIC)) {
  isPng = true;
} else if (!startsWith(bytes, JPG_MAGIC)) {
  console.error(`gate: ${name} is neither a PNG nor a JPEG file`);
} else {
  isPng = false;
}

if (isPng && bytes.length >= 24) {
  const wide = bytes.readUInt32BE(16);
  const tall = bytes.readUInt32BE(20);
  if (wide > MAX_SIDE || tall > MAX_SIDE) {
    console.error(
      `gate: ${name} is ${wide}x${tall}, over the ${MAX_SIDE}x${MAX_SIDE} limit`,
    );
  }
}

mkdirSync(outDir, { recursive: true });
writeFileSync(to, bytes);

const back = readFileSync(to);
if (!back.equals(bytes)) {
  throw new Error(`copy mismatch: ${to} differs from ${from}`);
}

console.log(`wrote ${to} (${bytes.length} bytes)`);

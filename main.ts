// news-image-20261205 v6 — entrypoint.
// Copies the committed entry.png (drawn by draw.py in this repo) to the
// output directory and verifies the copy landed whole. Deterministic:
// two runs produce byte-identical output.
import { copyFileSync, mkdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = resolve(process.argv[2] ?? join(here, "out"));
const src = join(here, "entry.png");
const dst = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);

const a = readFileSync(src);
const b = readFileSync(dst);
if (!a.equals(b)) {
  throw new Error("entry.png copy mismatch: bytes differ after copy");
}
const md5 = createHash("md5").update(b).digest("hex");
const bytes = statSync(dst).size;
writeFileSync(join(outDir, "entry.md5"), md5 + "  entry.png\n");
console.log(JSON.stringify({ out: dst, bytes, md5, identical: true }));

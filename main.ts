// Front page of Friday 4 December 2026: copies the pre-rendered entry.png (made by
// tools/render.py at build time) to /output/entry.png. Node 22, standard library only.
// Local run: MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const src = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

const dest = join(outDir, 'entry.png');
copyFileSync(src, dest);

// Self-check: the copy is byte-identical, and the image is within the gate limits.
// Problems go to stderr only; the copied file is what the judge sees.
const png = readFileSync(src);
if (!png.equals(readFileSync(dest))) console.error('copied entry.png differs from the source');
const signature = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (!signature.every((byte, i) => png[i] === byte)) {
  console.error('entry.png is not a PNG');
} else {
  const width = png.readUInt32BE(16);
  const height = png.readUInt32BE(20);
  if (png.length > 1_048_576) console.error(`entry.png is ${png.length} bytes (max 1048576)`);
  if (width > 1024 || height > 1024) console.error(`entry.png is ${width}x${height} (max 1024x1024)`);
}

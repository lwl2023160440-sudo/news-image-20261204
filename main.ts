// News-image entry (Node 22, standard library only).
// Copies the entry.png beside this file to /output/entry.png.
// Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, 'entry.png');
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const target = join(outDir, 'entry.png');

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

// The grader runs this program twice and both runs must write the
// same bytes, so verify the copy landed intact before reporting.
const copied = readFileSync(target);
const original = readFileSync(source);
if (!copied.equals(original)) {
  console.error('picture: copied entry.png differs from the source entry.png');
  process.exit(1);
}

// Self-check against the gate limits (1 MiB, 1024x1024): report on
// stderr when the picture is past a limit, so a local run shows it.
const bytes = statSync(target).size;
const head = readFileSync(target).subarray(0, 33);
const problems: string[] = [];
if (bytes > 1048576) {
  problems.push(`picture cap: entry.png is ${bytes} bytes (max 1048576)`);
}
if (head.length < 24 || head[0] !== 0x89 || head[1] !== 0x50) {
  problems.push('picture: entry.png is not a PNG (bad signature)');
} else {
  const width = head.readUInt32BE(16);
  const height = head.readUInt32BE(20);
  if (width > 1024 || height > 1024) {
    problems.push(`picture cap: entry.png is ${width}x${height} pixels (max 1024x1024)`);
  }
}
for (const line of problems) console.error(line);

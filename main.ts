// news-image-20261129 entry (Node 22, standard library only):
// the image is drawn by draw_news.py and held in this repository;
// this program copies it to /output/entry.png.
import { copyFileSync, existsSync, mkdirSync, readdirSync, readFileSync, rmSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = fileURLToPath(new URL('.', import.meta.url));
const out = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

// Clear /output's CONTENTS only — never delete /output itself:
// the grader's /output is a mount, and deleting it fails the run.
mkdirSync(out, { recursive: true });
for (const entry of readdirSync(out)) rmSync(join(out, entry), { recursive: true, force: true });

const src = join(here, 'entry.png');
if (!existsSync(src)) {
  console.error('entry.png not found beside main.ts');
  process.exitCode = 1;
} else {
  copyFileSync(src, join(out, 'entry.png'));
  // Self-check: the written file must be a whole PNG (8-byte signature)
  // of the same size as the source; fail loudly instead of handing in
  // a truncated copy.
  const dst = join(out, 'entry.png');
  const head = readFileSync(dst).subarray(0, 8);
  const pngSig = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
  if (!head.equals(pngSig) || statSync(dst).size !== statSync(src).size) {
    console.error('entry.png failed its self-check after copying');
    process.exitCode = 1;
  }
}

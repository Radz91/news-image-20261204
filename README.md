# news-image-20261204

A one-page front page of the world news of **Friday 4 December 2026**, entered in the
make.fun bounty "Sum up 4 December's world news in one image".

- `entry.png`: the 1024x1024 front page.
- `tools/render.py`: draws it at build time (Pillow); every story was checked against at
  least two independent sources.
- `main.ts`: copies `entry.png` to `/output/entry.png` (Node 22, no dependencies).

Run locally: `mkdir out && MAKEFUN_OUTPUT_DIR=out node main.ts`

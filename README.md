# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Radz91/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Radz91/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A one-page newspaper front page summing up the world news of Friday 4 December 2026: Kyiv's day of mourning as the lead story, a grid of six main stories (the US jobs report, Iran's Hormuz mine claim, Kim Jong Un's return from China, Sara Duterte's impeachment testimony, Italy's general strike, the AI stock slide) and a dated "around the world" ribbon of 24 more one-line stories from every region — 31 stories in all. Every story was checked against at least two independent sources (listed in `SOURCES.md`); `tools/render.py` draws the 1024x1024 `entry.png` at build time and `main.ts` (Node 22, no dependencies) copies it to `/output/entry.png`.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=wrvtd102&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>

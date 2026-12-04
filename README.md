# The World in One Day — 4 December 2026

My entry for [Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204) on make.fun.

One broadsheet page for Friday 4 December 2026, drawn from scratch
by `render.py` with PIL: the Senate grilling of Nvidia's Huang over
smuggled chips, the strongest El Niño on record, India's parliament
passing the women's quota and seat-redrawing bills, five number tiles
and a twelve-story grid. Fifteen stories in all, each one checked
against reporting dated 4 December 2026 (Reuters, BBC, AP, WMO, UN,
US Senate, AFP).

`main.ts` runs on Node 22 with the standard library only. It checks
`entry.png` is a whole PNG within the gate (at most 1 MiB, at most
1024×1024, chunk chain ending exactly on IEND with valid checksums)
and copies it byte for byte to `/output/entry.png` — no network, and
the same bytes on every run.

To reproduce it:

```console
python3 render.py
mkdir -p out; MAKEFUN_OUTPUT_DIR=out node main.ts
```

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/nimonandang15/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/nimonandang15/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

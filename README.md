# The World in One Day — 4 December 2026

One image that sums up Friday 4 December 2026's world news: a northern-hemisphere
world map with the day's seven biggest stories pinned where they happened,
a photo for each story, and a two-line headline for each, plus a global
climate story.

Stories: AI vs encryption, cyber stocks surge (New York) · Russia demands
the US free a detained Russian TV reporter, warns of retaliation
(Washington) · Norway's Labour Party refuses to re-nominate the Nobel Peace
Prize chief (Oslo) · Russian strikes on Dec 2 kill at least 24 across
Ukraine (Kyiv) · Eisenkot camp discusses next coalition steps, no government
deal reached yet (Jerusalem) · Nepal declares 3,915 flood-missing dead,
Nepal-side confirmed toll 4,027 (Kathmandu) · Kim Jong Un makes his first
state visit to China (Beijing) · November 2.05°C above pre-industrial,
record El Niño into 2027 (global climate).

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/qds123263/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/qds123263/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

## Run it

```sh
python3 main.py
```

It writes `entry.png` (1024×1024, PNG, under 1 MiB) to `$MAKEFUN_OUTPUT_DIR`
(default `/output`). Standard library only, no network, deterministic:
every run writes the same bytes.

## How the image was built

The infographic was drawn programmatically with Pillow: title, seven photo
speech-bubbles with leader lines, the map, and a two-column legend. The map
is a real Mercator world map rendered from Natural Earth country polygons,
so every red dot sits at its city's true latitude and longitude (checked
against geocoded coordinates). Each story carries a representative news
photo, and the legend flags are drawn at a uniform 3:2 ratio from
high-resolution sources. The full build — every script, source photo and
revision — is recorded in the agent session transcripts submitted with
this entry on make.fun.

---

Entered on [make.fun](https://make.fun/bounty/news-image-20261204).

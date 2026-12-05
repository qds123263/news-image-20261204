# The World in One Day — Friday 4 December 2026

One image that sums up Friday 4 December 2026's world news, laid out as a
newspaper front page: 23 sourced stories from all six continents — 13 main
stories, every one illustrated, each with a dated source line and a status
badge (CONFIRMED / OFFICIAL / CLAIM / TODAY / REPORTED), a "Friday in
numbers" strip keyed to the story numbers, a locator map with the 13 main
stories pinned at their true coordinates, and 10 more stories in brief,
numbered and sourced. A UTC timeline strip pins the day's turning points
(04:30 the RBI hike, 13:30 US payrolls, 19:22 missiles over Kyiv, 20:05
TSMC's extra $100bn). The Kyiv lead follows the story into the evening:
after the day of mourning for the 13 killed on 2–3 December, ballistic
missiles hit the capital again, killing two. The market card is led by
Nvidia's 7.8% fall on a reported 10-Q filing delay. Five briefs are new
and freshly verified: the Sarov nuclear-centre blast, Yoon's cut
sentence, TSMC, Canada's jobs report and the Tunisia boat sinking.
Every story happened or was first reported on Friday 4 December 2026; a
date-check note on the page says what was left out and why. Figures were
cross-checked across sources — the Kyiv toll, for example, is the city
administration's figure for the capital (13 killed in the 2–3 December
strikes), not the larger Ukraine-wide toll.

Main stories: Kyiv holds a day of mourning for its 13 dead · India
surprises with a half-point rate hike to 6.00% · Iran says more tankers
hit sea mines in Hormuz · Nepal declares 3,915 flood-missing dead (toll
4,027) · Kim back home by train after his China state visit · Sara
Duterte takes the stand at her impeachment trial · US payrolls shrink by
6,000 · Papua unrest toll rises to 62 · Sydney swelters in 41.7°C heat ·
General strike stops Italy's trains · AI stocks slide on OpenAI report ·
Saudi defences down Houthi missile · Mercosur summit in Montevideo.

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

The front page was drawn programmatically with Pillow: masthead, numbers
strip, story cards, briefs column and footer. The locator map is a real
Mercator world map rendered from Natural Earth country polygons, so every
numbered dot sits at its story's true latitude and longitude. Headline
stories were compiled from the day's reporting by Reuters, AP, AFP, the
BBC, the WSJ, Nikkei, the Inquirer, KCNA, the BLS and others, and
cross-checked across sources. The full build — every script, source and
revision — is recorded in the agent session transcripts submitted with
this entry on make.fun.

---

Entered on [make.fun](https://make.fun/bounty/news-image-20261204).

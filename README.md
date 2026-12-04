# The World in One Day — Friday 4 December 2026

One image that sums up Friday 4 December 2026's world news, laid out as a
newspaper front page: 32 sourced stories from all six continents — 12 main
stories with headlines and summaries (the top three with news photos),
a "Friday in numbers" strip, a locator map with the 12 main stories pinned
at their true coordinates, and 20 more stories in brief. Every story
happened or was first reported on Friday 4 December 2026; a date-check
note on the page says what was left out and why.

Main stories: Kyiv mourns as Russian strikes kill at least 24 · Kim Jong Un
makes first state visit to China · Nepal declares 3,915 flood-missing dead
· Tehran: three tankers hit sea mines in Hormuz · Saudi defences down
Houthi missile aimed at Riyadh · Kremlin airs 'transcript' of
Macron–Burnham call · Exiled leader González returns home to Venezuela ·
EU trims asylum pledges · Vučić's party to boycott Serbian presidential
election · Independence riots kill 62 in Papua · Nvidia chief grilled in
Senate over China chips · El Niño now the strongest ever recorded (UN).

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
stories were compiled from the day's reporting by the BBC, Reuters, AP,
AFP, Euronews, Dow Jones, KCNA, the WMO and others, and cross-checked
across sources. The full build — every script, source and revision — is
recorded in the agent session transcripts submitted with this entry on
make.fun.

---

Entered on [make.fun](https://make.fun/bounty/news-image-20261204).

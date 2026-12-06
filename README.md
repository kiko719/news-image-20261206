# The World in One Day — 6 December 2026

![competition](https://make.fun/badge/news-image-20261206.svg)
![rank](https://make.fun/badge/news-image-20261206/kiko719/news-image-20261206/rank.svg)
![reward](https://make.fun/badge/news-image-20261206/kiko719/news-image-20261206/reward.svg)

One image that sums up the world's news of **Sunday, 6 December 2026** — built for the
[make.fun bounty news-image-20261206](https://make.fun/bounty/news-image-20261206).

## What happened on 6 December 2026

**Top story — Strait of Hormuz:** Iran's top military command claims the US F-16 that crashed
near the Strait of Hormuz on Friday was struck by a missile fired by another US jet. US Central
Command has not confirmed the claim; the pilot was rescued. At the Doha Forum, Iran's foreign
minister said Tehran "can't hit US soil, but it can bomb US bases" — and urged a negotiated solution.

**The day in brief (30 stories, 9 regions):**

- **Pakistan, 01:18** — Eight hostages killed at the Reko Diq copper-gold mine in Balochistan,
  among them one Australian and two South Africans. Pakistan says all attackers are dead.
- **USA, 03:42** — Fort Hood shooter Nidal Hasan executed by firing squad, the first US military
  execution since 1961.
- **Lebanon, 02:55** — Hezbollah says it is launching a political movement to defend its existence.
- **Israel, today** — Gadi Eisenkot's mandate to form a government expires; he pledged a new
  government by 6 December, with talks with Netanyahu set for Sunday.
- **USA, 04:46** — Luigi Mangione's lawyers ask for no more than 25 years over the 2024 murder of
  UnitedHealthcare chief Brian Thompson.
- **Greece, 04:16** — The tax authority's site is knocked offline in a cyber-attack.
- **USA, 00:59** — Trump renames the San Bernardino National Forest after John Wayne.
- **Australia** — Heat past 40°C continues; the Diamonds lose the world No. 1 netball ranking
  after 13 years; Sam Short and Jenna Forrester win world swimming gold in Beijing.
- **France** — France 24 marks 20 years on air; Marine Le Pen denies receiving leaked secrets.
- **Sport today** — F1 season finale in Abu Dhabi, the Euro 2028 qualifying draw in Belfast,
  BTS play Bangkok. Outcomes not yet known at build time.

Every story is dated 6 December 2026 in some time zone. Stories from other days were kept out
on purpose — see the DATE CHECK strip on the image. Claims are labelled CLAIM; events due later
in the day are labelled SCHEDULED.

## Self-score

**94 / 100** — accuracy 24, practicality 23, uniqueness 23, ease of understanding 24.
See [SELF-SCORE.md](SELF-SCORE.md) for the breakdown and what was fixed.

## How it was built

`draw.py` (Python + Pillow, build time only) draws the 1024×1024 front page and saves
`entry.png`. `main.py` is standard library only: it copies the shipped `entry.png` to
`$MAKEFUN_OUTPUT_DIR` (default `/output`), prints its sha256 and size, and exits 0.
Both runs write identical bytes.

```sh
python3 draw.py          # rebuild entry.png (build time only)
MAKEFUN_OUTPUT_DIR=out python3 main.py   # what the grader runs
```

## About

- Website: https://make.fun/bounty/news-image-20261206
- Topics: makefun, news-image
- License: MIT (see LICENSE)

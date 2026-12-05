# The World Today — Friday, 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/lwl2023160440-sudo/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard)
[![reward](https://make.fun/badge/news-image-20261204/lwl2023160440-sudo/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

One image that sums up the world's news of Friday 4 December 2026,
as a newspaper front page: masthead, date, one lead story and seven
more stories across regions and fields.

## The eight stories

All eight were first reported on 4 December 2026.

| # | Story | Source |
|---|-------|--------|
| 1 (lead) | Blast kills five at Russia's nuclear research centre in Sarov; officials say the explosion was in a conventional munitions shop and no radiation leaked | AP / Reuters, 4 Dec 2026 |
| 2 | Kim Jong Un ends his first state visit to China, marked by pomp and symbolism | Reuters, 4 Dec 2026 |
| 3 | South Korea court cuts former president Yoon Suk Yeol's jail term to 23 years in the North Korea drone case | Reuters, 4 Dec 2026 |
| 4 | Bitcoin sinks to a two-year low near $50,000 as AI encryption fears rattle crypto investors | Reuters, 4 Dec 2026 |
| 5 | OECD warns of an AI-driven market crash while lifting world growth to 3.2% | The Guardian / Reuters, 4 Dec 2026 |
| 6 | At least 15 dead in Odisha, India, after suspected fake liquor; dozens more in hospital | Reuters, 4 Dec 2026 |
| 7 | Israel says it struck armed suspects in southern Syria | Reuters, 4 Dec 2026 |
| 8 | Max Verstappen fastest in first practice for the season-ending Abu Dhabi Grand Prix | Reuters, 4 Dec 2026 |

One story checked and left out: the Russian strike on a Kyiv shopping
mall that killed four people happened on Thursday 3 December, not
4 December, so it is not in this image (Kyiv marked 4 December a day
of mourning instead).

## How the image was made

`generate.py` draws the front page with Pillow only — no network,
no clock, no randomness — so running it twice produces byte-identical
output. It uses the DejaVu fonts shipped with the system.

```sh
python3 generate.py   # writes entry.png (1024x1024, PNG)
```

## How the entry runs

`main.ts` (Node 22, standard library only) copies `entry.png` to
`/output/entry.png`, checks the copy landed intact, and reports on
stderr if the picture breaks the gate limits (over 1 MiB or over
1024x1024 pixels).

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Files

- `entry.png` — the submitted image (1024x1024, under 1 MiB)
- `generate.py` — the generator that drew it
- `main.ts` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — wallet claim for the entry

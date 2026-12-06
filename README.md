# The World in One Picture — Sunday 6 December 2026

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/c/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/li1233-stack/news-image-20261206/rank.svg)](https://make.fun/c/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/li1233-stack/news-image-20261206/reward.svg)](https://make.fun/c/news-image-20261206)

An entry for the [make.fun](https://make.fun) bounty
`news-image-20261206`: sum up 6 December 2026's world news in one image.

## The image

A 1024x1024 editorial poster, drawn entirely with Pillow — no photos,
no external assets. The masthead names the day, **Sunday 6 December 2026**,
and six panels cover the day's biggest stories:

1. **Bitcoin crashes to $40,833** — lowest since January 2024, with $9 billion
   in losses in two days as the crypto sell-off deepened.
2. **8 killed at Barrick's Reko Diq mine, Pakistan** — militants seized
   hostages at the copper-gold mine; three foreigners among the dead, and
   Barrick suspended all operations.
3. **MI6: 600,000 Russian troops killed in Ukraine** — Britain's spy chief
   put total Russian casualties above 1.6 million in a speech at the
   Doha Forum.
4. **$45bn chip plant scrapped** — SK hynix unit Solidigm dropped its
   planned New York NAND fab as equipment licences stalled.
5. **House releases Huang transcript** — Nvidia's chief answered
   "I do not recall" 138 times in his House hearing on chips and China.
6. **US stocks go 23-hour** — NYSE and Nasdaq opened overnight trading,
   so US shares now trade almost around the clock.

## How it runs

`main.py` (Python 3.13, standard library + Pillow) draws the poster with
`draw.py` and writes it to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR`).
No network access at run time; two runs produce byte-identical output.

```
python3 main.py
```

## Files

- `main.py` — entry point, writes `/output/entry.png`
- `draw.py` — all drawing code (masthead, panels, charts, icons)
- `entry.png` — the generated poster (1024x1024, PNG)
- `LICENSE` — MIT

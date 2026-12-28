# Citation

Invented analyses of Chemistry 3.0, Volume E4, Chapter 3, made on 2026-12-28 by `fetch.py`. The source is this book, <https://github.com/tamnd/chemistry3-handbook>, and there is no other one. No stone and no instrument stands behind them.

## Files

| File | What it holds |
| --- | --- |
| `extract/three-crystals.csv` | three analyses A, B and C in percent by mass, for the data lab |
| `extract/zoned-feldspar.csv` | calcium oxide and sodium oxide at six places from the middle of a feldspar to its rim, for a problem |

## How the numbers were chosen

A is an olivine with 18 percent iron in its seats, and B a plagioclase with 56 percent anorthite. C is a mixture by mass of three parts olivine and one part pyroxene. The feldspar has rings whose calcium falls, jumps up once and falls again.

## Uncertainty

Each number of `three-crystals.csv` got a random scatter of 0.3 percent of itself, with a fixed seed, and was rounded to 0.1. The seed was not changed after a look at the result. The numbers of `zoned-feldspar.csv` are only rounded.

# Citation

Invented records of Chemistry 3.0, Volume P9, Chapter 2, made on 2026-12-28 by `fetch.py`. The source is this book, <https://github.com/tamnd/chemistry3-handbook>, and there is no other one. No substance, no machine and no die stands behind them.

## Files

| File | What it holds |
| --- | --- |
| `extract/digits.csv` | 480 random digits from 1 to 6, the list for a reader who has no die |
| `extract/lab-by-list.csv` | what comes out when both runs of the lab are played with this list: run A from line 1, run B from line 7 |
| `extract/counts.csv` | 50, 500 and 5000 photons of an invented glow with a lifetime of 3.0 ns, in boxes of 0.5 ns, and the mean arrival times |

## How the numbers were chosen

The seed of the digits is the second one that we tried. With the first one run A needed only 208 throws, two scatters less than expected, and we wanted a first run with a usual outcome. The seeds of the photons are the first ones.

## Uncertainty

The scatter is the point of these records. A count of N has a scatter of about the root of N. The mean of N arrival times has a scatter of 3.0 ns divided by the root of N.

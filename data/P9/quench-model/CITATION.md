# Citation

Invented records of Chemistry 3.0, Volume P9, Chapter 6, made on 2026-12-28 by `fetch.py`. The source is this book, <https://github.com/tamnd/chemistry3-handbook>, and there is no other one. No substance, no machine and no die stands behind them.

## Files

| File | What it holds |
| --- | --- |
| `extract/digits.csv` | 480 random digits from 1 to 6, the list for a reader who has no die |
| `extract/lab-by-list.csv` | what comes out when both runs of the lab are played with this list: the thief from line 1, the pairs from line 7 |
| `extract/tubes.csv` | five tubes with a partner that has no name: photons that were counted and the lifetime of the glow |
| `extract/decays.csv` | photons in boxes of 2 ns for one glow without a partner and for two glasses with half of its light |

## How the numbers were chosen

- **Tubes:** 20,000 photons and 12.0 ns without the partner, a constant of 60 L/mol, and collisions only.
- **Decays:** 4000 photons and 10 ns without a partner. In glass A half of the molecules are dark from the start. In glass B all are excited, and each lives 5 ns.
- **Digits:** the seed is the fourth one that we tried. The first three gave 37 lights, 216 throws and 168 throws in one of the runs, each more than one scatter from the expected number, and we wanted a first run with a usual outcome. The seeds of the photons are the first ones.

## Uncertainty

A count of N scatters by about the root of N. The lifetimes of the tubes have a scatter of 0.1 ns.

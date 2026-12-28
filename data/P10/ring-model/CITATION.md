# Citation

Invented records of Chemistry 3.0, Volume P10, Chapter 13, made on 2026-12-28 by `fetch.py`. The source is this book, <https://github.com/tamnd/chemistry3-handbook>, and there is no other one. No machine, no body and no radioactive atom stands behind them.

## Files

| File | What it holds |
| --- | --- |
| `extract/pairs.csv` | thirty pairs of clicks on a flat ring of forty detectors, two numbers in each row |
| `extract/answer.csv` | where each pair comes from: source P, source Q, or chance |

## How the numbers were chosen

The ring has a radius of 40 mm on the sheet, and number 40 is at the top. Source P lies at (14, 10) mm from the middle and source Q at (-18, -8) mm. Fifteen lines were drawn in a random direction through P and ten through Q, each through a point that scatters by 0.8 mm. For each of five more pairs the two ends belong to two different decays, so the line has no meaning. The order of the rows is random, with a fixed seed.

## Uncertainty

A detector on this sheet is 6.3 mm wide, so a line drawn from middle to middle misses its source by up to about 3 mm. A real ring has many more and much smaller detectors, and it stands around a body and not around two points.

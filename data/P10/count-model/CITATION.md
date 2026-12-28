# Citation

Chemistry 3.0, Volume P10, Chapter 4, *How Sure Is a Count?* The files are a **model**: counts by chance with means that we chose. No counter was used, and no soil and no moss was looked at. The source is this book, <https://github.com/tamnd/chemistry3-handbook>. The places and shares of the lines come from `data/P10/gamma-lines`.

## Files

| File | What it holds |
| --- | --- |
| `extract/hundred.csv` | a hundred minutes with the same mean, 9.5 clicks |
| `extract/blocks.csv` | ten blocks of twenty minutes for the data lab. Nine have the mean 9, and block G has the mean 12 |
| `extract/soil.csv` | a model spectrum of gamma rays from soil, in steps of 1 keV. The places and shares of the lines are those of `data/P10/gamma-lines`. The strength of each nuclide, the efficiency of the crystal, the width of the peaks and the slope below them are chosen |
| `extract/soil-peaks.csv` | the counts within 4 keV of seven peaks, and the counts below them, taken from the two sides |
| `extract/moss.csv` | a model spectrum from 560 to 840 keV for a problem |

## What the model leaves out

- The rays that come back from the walls of a shield, the peaks that lose one or two rays of 511 keV, and sums of two rays that arrive together.
- Hundreds of weak lines of the daughters of uranium and thorium.
- The dead time of the counter.
- The slope below the peaks is a simple function. A real one has steps and bumps.

## Uncertainty

The scatter is the point of these records. Each count of clicks has a doubt of about its own root. The mean behind it is exact, because we chose it. An area in `soil-peaks.csv` is a difference of two counts, so the squares of both doubts add. The numbers say how counts by chance behave. They say nothing about a real soil or a real moss.

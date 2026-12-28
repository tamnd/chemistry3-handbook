# Citation

Invented records of Chemistry 3.0, Volume P10, Chapter 3, made on 2026-12-28 by `fetch.py`. The source is this book, <https://github.com/tamnd/chemistry3-handbook>, and there is no other one. No substance, no counter and no die stands behind them.

## Files

| File | What it holds |
| --- | --- |
| `extract/digits.csv` | 1000 random digits from 1 to 6, the list for a reader who has no dice |
| `extract/labs-by-list.csv` | what comes out when the two labs are played with this list: a hundred atoms from line 1, two steps from line 15 |
| `extract/ten-games-of-100.csv` | ten games with a hundred atoms and a chance of 1/6 in each round |
| `extract/ten-games-of-1000.csv` | ten games with a thousand atoms, twenty rounds |
| `extract/pile.csv` | counts of an invented mixture of two nuclides on twelve days, for the data lab |

## How the numbers were chosen

The mixture has 8000 counts from a nuclide with a half-life of 3.0 days and 1000 counts from one with 20 days, in the mean on day 0. Each count was drawn at random around its mean. No seed was changed after a look at the result.

## Uncertainty

The scatter is the point of these records. A count of N in `pile.csv` has a scatter of about the root of N. Of 100 atoms with the chance p to be left, the number that is left scatters by the root of 100 p (1 - p), which is 5 at most.

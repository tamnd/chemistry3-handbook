# Citation

No source: these runs are **computed, not measured**. `fetch.py` makes each rate from the rate law of Chapter 10 of I3 and adds a small error with a fixed seed. Anybody can run the program again: <https://github.com/tamnd/chemistry3-handbook/blob/main/data/I3/hydrogenation-runs/fetch.py>.

## Files

| File | What it holds |
| --- | --- |
| `extract/runs.csv` | eight runs: the amounts of rhodium, hydrogen, alkene and free phosphine as multiples of those in the first run, and the rate as a multiple of the rate that the law gives for the first run |

## Uncertainty

- Each rate has an error drawn from a normal distribution with a width of 2 percent, and it is rounded to two decimals.
- The number 9 in the program says that one rhodium in ten can work in the first run. We chose it so that a hand calculation shows it. For the real complex the share is far smaller.
- A real flask has more than one form that waits, such as a pair of two metals. The model leaves them out.
- The table has multiples only. It holds no real amount, no pressure and no temperature.

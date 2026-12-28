# Citation

No source: these runs are **computed, not measured**. `fetch.py` makes each rate from the two rate laws of Chapter 11 of I3 and adds a small error with a fixed seed. Anybody can run the program again: <https://github.com/tamnd/chemistry3-handbook/blob/main/data/I3/carbonylation-runs/fetch.py>.

The factor 700 between the two complexes of iridium is measured: A. Haynes and others, *Journal of the American Chemical Society* **126**, 2004, 2847 to 2861, [doi 10.1021/ja039464y](https://doi.org/10.1021/ja039464y), read in the abstract only.

## Files

| File | What it holds |
| --- | --- |
| `extract/rhodium.csv` | eight runs with rhodium: the amounts of metal, iodomethane, carbon monoxide and free iodide as multiples of those in the first run, a helper (0 or 1), and the rate as a multiple of the rate that the law gives for the first run |
| `extract/iridium.csv` | the same eight runs with iridium. Its rates are multiples of its own first run, so the two tables do not say which metal is faster |

## Uncertainty

- Each rate has an error drawn from a normal distribution with a width of 2 percent, and it is rounded to two decimals.
- The share of one in a hundred for the complex with three carbon monoxide in the first run, and the helper that takes one half of the free iodide, are chosen.
- A real reactor has more species, and its orders change with the amounts. The model leaves this out.
- The tables have multiples only. They hold no real amount, no pressure and no temperature.

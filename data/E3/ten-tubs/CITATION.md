# Citation

Invented for this book. Nothing in this folder is measured, no tub was bought, and there is no source to fetch. `fetch.py` holds the ten labels and computes the rest.

## What the numbers are

Ten labels of tubs of ice cream: volume, mass, fat and a price in made-up coins. They have the sizes and the overruns that real tubs can have, from 25 to 129 percent, but they are the labels of no product. Label T6 is wrong on purpose: its mass and its volume cannot both be right.

| File | What it holds |
| --- | --- |
| `extract/tubs.csv` | the ten labels |
| `extract/worked.csv` | density, overrun, share of air, price for a litre and for a kilogram, and grams of fat in 100 mL, computed from the labels |

## Uncertainty

One round density, 1.10 g/mL, stands for the mix of all ten tubs. Real mixes differ by some hundredths, and this moves each overrun by a few percent. A real label also has a tolerance, which is not in these numbers.

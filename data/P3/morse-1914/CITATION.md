# Citation

H. N. Morse, *The Osmotic Pressure of Aqueous Solutions*, Carnegie Institution of Washington, Publication 198 (1914). Scan: <https://archive.org/details/osmoticpressureo00morsuoft>.

The book reference is `morse1914` in `refs/morse1914.yaml`.

## What was measured

Morse and his co-workers put a solution of cane sugar into a porous clay cell with a membrane of copper ferrocyanide in its wall. The cell stood in pure water, and a manometer showed the pressure at which no more water went in. The strengths are "weight-normal": 0.1 to 1.0 mol of sugar in 1000 g of water, which this handbook calls 0.1 to 1.0 mol/kg.

## Files

| File | Page | What it holds |
| --- | --- | --- |
| `extract/table-60.csv` | 184 | Table 60: the mean osmotic pressure of cane sugar in atm, for ten strengths and twelve temperatures from 0 to 80 °C |
| `extract/table-7.csv` | 104 | Table 7: the volume at 0 °C of the solution made with 1000 g of water, in cm³ |
| `extract/table-8.csv` | 107 | Table 8: how far cane sugar and glucose lower the freezing point, in K |

An empty cell means that Morse gives no value. At 70 °C the table begins at 0.5 mol/kg, and at 80 °C it has only 0.8, 0.9 and 1.0 mol/kg.

## Two readings

The numbers were typed from images of the three pages. The text layer of the scan was made by another program. `fetch.py DIR` looks for each of the 139 numbers in the text layer of its table, and finds them all. No person has compared the files with the book yet.

## Uncertainty

- Morse prints 2.462 atm (0.1 mol/kg, 0 °C) in brackets.
- On page 185 he says that the ratios to the gas pressure from 0 to 25 °C deviate by 0.15 percent as a mean and by 0.3 percent at most.
- The unit is the atmosphere of 760 mmHg, 1.01325 bar.
- Cane sugar in water can slowly split into glucose and fructose, and this raises the pressure. Morse tested his sugar and his used solutions for it. We cannot check how well the tests worked in the warm runs.

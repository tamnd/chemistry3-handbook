# Citation

M. Straková and others, "Effects of Repeated Thermo-Mechanical Processing on the Degradation Behavior of Bottle-Grade PET Under Controlled Conditions", *Polymers* 18, 416 (2026), doi 10.3390/polym18030416. The book reference is `strakova2026`. The article is at https://pmc.ncbi.nlm.nih.gov/articles/PMC12899093/.

## Files

- `extract/rounds.csv`: one row for each number of rounds in the extruder. The book prints these numbers.

| Column | What it holds | Where it stands |
| --- | --- | --- |
| `rounds` | rounds in the extruder | Table 1 |
| `minutes` | time in the extruder in all | the axis of the graphs |
| `Mn`, `Mw` | number average and mass average in g/mol | Figure 3 |
| `dispersity` | dispersity | Figure 4 |
| `viscosity` | limiting viscosity number in dL/g | Figure 5 |
| `crystals` | crystalline share in percent | Figure 9 |

## Two readings

The paper has no table of these values. They were read from the graphs. `extract/rounds.csv` was read by an AI agent with the eye. `extract/rounds-second-reading.csv` is a second reading by a program that finds the middle of each point and measures its height between two grid lines. The two agree within half a percent, which is about one point of the picture, so neither of them is a fault of the other. `fetch.py --check` fails when they differ by more. `SHA256SUMS` has the checksums of the four pictures, `polymers-18-00416-g003.jpg` for Figure 3 and so on, as the page of the article gave them on 2026-12-28. No person has compared them with the graphs.

## Uncertainty

- The error bars of the paper are about 2000 g/mol for the number average, 3000 g/mol for the mass average and 0.2 for the dispersity.
- The mass average divided by the number average gives 2.59, 2.94, 2.94, 2.62 and 2.89. The points of Figure 4 are 3.02, 2.54, 2.50, 2.61 and 2.88.
- The abstract says that the limiting viscosity number falls from about 0.80 to 0.65 dL/g. The points of Figure 5 go from 0.84 to 0.52.
- The authors found the limiting viscosity number from the melt flow rate, with a calibration curve, and not in a solution.

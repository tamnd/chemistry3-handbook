# Citation

J. A. Purton, J. D. Blundy and N. L. Allan, "Computer simulation of high-temperature, forsterite-melt partitioning", American Mineralogist 85, 2000, pages 1087 to 1091. Read on 2026-12-28 in the copy of <https://www.chm.bris.ac.uk/pt/allan/Research/papers/partition-ammin-2000.pdf>. The book reference is `purton2000`.

## What was measured

Powders of magnesium oxide and silicon dioxide with traces of nine metals were molten at 1600 degrees Celsius, then kept at 1590 for 13 hours and dropped into water. After this, crystals of forsterite lay in a glass that had been the melt. The amounts of the metals in both were measured with an ion probe (SIMS) and with an electron microprobe (EMP). A coefficient is the share by mass in the crystal divided by the share by mass in the glass.

## Files

| File | What it holds |
| --- | --- |
| `extract/coefficients.csv` | ten coefficients with one standard deviation, the method, and the radius of the ion with six neighbours from `data/E4/ion-radii` |

## Uncertainty

- The errors are those of the paper, one standard deviation from six crystals and five places in the glass.
- For calcium we took the number of the electron microprobe, 0.024. The table prints 0.217 for the ion probe. The curve and the figure of the paper fit 0.0217, so we think that a zero is missing in print.
- For cobalt, nickel and zinc both methods gave a number, and they agree within the errors. We took the ion probe, which has the smaller ones.
- The authors write that a hundred thousandth of glass in the crystal raises the coefficient of barium ten times. So the number for barium is an upper limit, and perhaps that of strontium is a little too high as well.
- `fetch.py` computes the curve of the authors with the numbers of their text.

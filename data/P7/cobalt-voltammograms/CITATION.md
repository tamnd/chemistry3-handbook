# Citation

Hongyuan Sheng, Jingwen Sun, Oliver Rodríguez, Benjamin B. Hoar, Weitong Zhang, Danlei Xiang, Tianhua Tang, Avijit Hazra, Daniel S. Min, Abigail G. Doyle, Matthew S. Sigman, Cyrille Costentin, Quanquan Gu, Joaquín Rodríguez-López and Chong Liu, *Autonomous closed-loop mechanistic investigation of molecular electrochemistry via automation*, data set, Zenodo, 2024, <https://zenodo.org/records/10587576>, CC BY 4.0. File `Source Data.zip`, in it `Fig. 2.xlsx`, sheets "Fig. 2a (0 mM n-BuBr)" and "Fig. 2a (20 mM n-BuBr)".

The paper to the data has the same title and authors: *Nature Communications* **15** (2024) 2781, <https://doi.org/10.1038/s41467-024-47210-x>, open access. The book references are `sheng2024data` for the data and `sheng2024` for the paper.

## What was measured

Cobalt(II) tetraphenylporphyrin, 1 mmol/L in dimethylformamide with 0.1 mol/L of tetrabutylammonium hexafluorophosphate, takes one electron at a disc of glassy carbon with a diameter of 3 mm. A platinum wire was the counter electrode. The potentials were measured against a silver electrode, and the file gives them against ferrocene. An instrument in a glovebox did the scans and corrected them for the resistance of the liquid by itself. The second sheet has 20 mmol/L of 1-bromobutane in the same solution; it reacts with the product. The conditions are from the paper.

## Files

| File | What it holds |
| --- | --- |
| `extract/curves.csv` | `bromobutane_mmol_L`, 0 or 20; `v_V_s`, the scan speed in volts in a second; `branch`, there (to more negative potentials) or back; `E_V`, the potential against ferrocene; `I_uA`, the current in microamperes. One row for each 4 mV |
| `extract/peaks.csv` | the lowest current on the way there and the highest one on the way back, with their potentials, from all rows of the source |

A negative current is a reduction, as in the source and in our book.

## Uncertainty

- The source has one row for each millivolt, so a distance of two peaks is known to 1 or 2 mV at best. The peaks are flat, and noise can shift them by a little more.
- The peak currents are counted from zero. A part of them, about 5 to 10 percent, is the current that fills the double layer.
- How much of the resistance the instrument left uncorrected is not in the file.
- At 0.01 and 0.02 V/s with bromobutane there is no clear peak on the way back. The table then has only the highest current, which can lie anywhere on the curve.

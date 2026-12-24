# Citation

Eva Fensterle, Frank Rabsahl, Jürgen Hunger, Florian Wilhelm, Joachim Scholta and Markus Hölzle, *Spatially Resolved Current Density and Electrochemical Impedance Spectroscopy in PEM Fuel Cells*, data set, Zenodo, 2026, <https://zenodo.org/records/19068126>, CC BY 4.0. File `Polcurve_Nominal_RHFC_BoL.csv`.

The paper to the data is <https://doi.org/10.1002/fuce.70057>, *Fuel Cells* 2026. The book reference is `fensterle2026` in `refs/fensterle2026.yaml`.

## What was measured

A stack of ten fuel cells with 280 cm² each, hydrogen with nitrogen on one side and air on the other. The current was set in steps, from 1.8 A/cm² down to zero and up again. A step lasts five minutes, or two minutes below 0.3 A/cm². The source has one row for each second.

## Files

| File | What it holds |
| --- | --- |
| `extract/load-points.csv` | 31 rows, one for each step. `step`; `direction`, which is down, zero or up; `I_set_A`, the current that was set; `seconds`, the length of the step; `j_A_cm2`, the current density; `U_V`, the mean voltage of the ten cells; `U_lowest_cell_V` and `U_highest_cell_V`; the temperatures of the cooling water at the inlet and the outlet and of the air at the outlet, in °C; `air_supply`, the ratio of the air that comes in to the air that is used; `U_scatter_mV`, the standard deviation of the voltage in the 30 seconds |

All values are means of the last 30 seconds of the step. The column U6 of the source is not a cell but the board that measures the current, so it is in no mean.

The sum in `SHA256SUMS` is from our own reading of the whole file on 2026-12-24. Its length is the one that the record gives, 220,143,705 bytes. The record gives an MD5 sum too. We did not compute that one.

## Uncertainty

- The scatter within the 30 seconds is 0.1 to 0.4 mV, and 8 mV at zero load, where the voltage was still falling.
- The way down and the way up differ by 1 to 14 mV, most of all at small loads. This is larger than the scatter, and a mean of both hides it.
- The ten cells differ from each other. The lowest and the highest are in the table.
- The temperature is not the same at all loads: the water leaves with 69 to 81 °C.
- The air supply is larger than 1.7 times the need at the four lowest loads. More dry gas for each ampere can dry the membrane.

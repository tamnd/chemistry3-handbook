# Citation

Paul F. Wacker, Ruth K. Cheney and Russell B. Scott, "Heat Capacities of Gaseous Oxygen, Isobutane, and 1-Butene from -30° to +90° C", *Journal of Research of the National Bureau of Standards* **38**, 651-659 (1947). doi:[10.6028/jres.038.046](https://doi.org/10.6028/jres.038.046).

The book reference is `wacker1947` in `refs/wacker1947.yaml`.

## What was measured

Oxygen flowed at a steady speed through a calorimeter with an electric heater. From the power, the flow and the warming the authors found the heat capacity at a constant pressure of about 1 atm. They took away the part that comes from the pressure, with two equations for the gas. The last column is not a measurement. It was computed from spectra, and the authors took it from an unpublished table of H. W. Woolley.

## Files

| File | Page | What it holds |
| --- | --- | --- |
| `extract/table-2.csv` | 655 | Table 2: the temperature in °C; the mean heat capacity at 1 atm; the same for the ideal gas, with the equation of Meyers and with that of Beattie and Bridgeman; the value from spectra. All in cal/(mol K) |

## Units

One calorie is 4.1833 international joules (footnote 1 of the table). The gas constant of the authors is 1.98714 cal/(mol K) (footnote 2). Divide by this number and the unit of the calorie drops out.

## Two typings

The table was typed two times from an image of the page, the first time row by row and the second time column by column. The same program typed both, and it knew the first typing. No person has compared the table with the paper yet. `fetch.py --check` compares the two typings, and it computes the gaps between the table and the spectra.

The paper says on page 655 that the values agree with the spectra within 0.04, 0.02 and 0.11 percent. The second and the third number follow from the table. The first does not: at -30 °C the two values of the table lie 0.065 and 0.050 percent off. We read the digits again on the image, and they are as typed. We do not know the reason.

## Uncertainty

- The authors estimate a probable error of 0.06 percent from the known sources of error, and of about 0.07 percent from the comparison with the spectra (page 658).
- The two columns for the ideal gas come from one and the same measurement. They are not two measurements.

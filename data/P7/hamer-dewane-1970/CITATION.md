# Citation

Walter J. Hamer and Harold J. DeWane, *Electrolytic Conductance and the Conductances of the Halogen Acids in Water*, NSRDS-NBS 33, National Bureau of Standards, Washington, D.C., 1970. The scan is at <https://archive.org/details/electrolyticcond33hame>.

The book reference is `hamer1970` in `refs/hamer1970.yaml`.

## What it is

The authors collected measured conductances of hydrochloric acid from many laboratories, brought them to one scale and drew one curve through them. Table 11, on page 24, has the values of that curve for round concentrations. So it is an evaluated table and not one series of measurements.

The equivalent conductance of the report is the molar conductivity of this book, because hydrochloric acid gives one charge of each sign. The unit of the report is ohm⁻¹ cm² equiv⁻¹. One of it is 10⁻⁴ S m²/mol.

## Files

| File | Page | What it holds |
| --- | --- | --- |
| `extract/table-11.csv` | 24 | `c_mol_L`, the concentration in mol/L, and `Lambda_25C`, the molar conductivity at 25 °C in 10⁻⁴ S m²/mol, up to 6.5 mol/L |

## Two readings

`extract/` was taken by a program from the text of the scan. `typed-again/` was typed from the image of the page. The two are the same in each number. Both readings were made by programs, and no person has compared the table with the paper yet.

## Uncertainty

- Table 12 of the report, page 25, gives the standard deviation of the measured values from the curve. At 25 °C it is 0.05 up to 0.01 mol/L, 0.14 up to 0.1 mol/L, 0.10 up to 3 mol/L and 0.15 above.
- The last printed digit is 0.1. The equations of Table 12 give each number of the table again within that digit.
- The values are smooth, so the scatter of the points about a line says nothing about the scatter of the measurements.

# Citation

Richard A. Robie and Bruce S. Hemingway, *Thermodynamic Properties of Minerals and Related Substances at 298.15 K and 1 Bar (10^5 Pascals) Pressure and at Higher Temperatures*, U.S. Geological Survey Bulletin 2131, 1995. [pubs.usgs.gov/bul/2131/report.pdf](https://pubs.usgs.gov/bul/2131/report.pdf).

The book reference is `robie1995` in `refs/robie1995.yaml`.

## Files

| File | What it holds |
| --- | --- |
| `extract/oxides.csv` | Eleven oxides from 298.15 K to at most 1800 K, 173 rows |
| `extract/log-k.csv` | The decimal logarithm of the constant of formation that the report prints in the same rows |
| `extract/elements.csv` | The standard entropy of ten elements at 298.15 K and the temperatures at which seven metals melt and four of them boil |
| `extract/uncertainty.csv` | The Gibbs energy of formation at 298.15 K with the uncertainty of the report |

The columns of `oxides.csv`:

| Column | What it is |
| --- | --- |
| `substance` | The oxide. PbO is the red form, H2O(g) is the ideal gas, Fe0.947O is wüstite with fewer iron ions than oxide ions |
| `T_K` | Temperature in kelvin |
| `S_J_per_molK` | Standard entropy, in J/(mol K) |
| `dfH_kJ_per_mol` | Enthalpy of formation from the elements in their stable form at this temperature, in kJ/mol |
| `dfG_kJ_per_mol` | Gibbs energy of formation at this temperature, in kJ/mol |

All values are for one formula unit and for 1 bar. The enthalpy of formation makes a step where the metal melts or boils, because the reference state of the element changes there. The report gives Fe2O3 at 950 K two times, for the two forms of the solid.

The pages of the tables in the report: Al2O3 174, CO 180, CO2 181, Cu2O 189, Fe0.947O 190, Fe2O3 192, H2O(g) 194, MgO 197, PbO 208, SnO2 219, ZnO 227. The elements stand on pages 68 to 117, and the uncertainties on pages 15 to 20.

## Two typings

`oxides.csv` was taken from the text layer of the report by a program, and two rows with errors of the scan (Al2O3 at 300 K and MgO at 500 K) were typed from the image. Then one program that reads images typed all rows a second time from the page images. The two are the same in each number. `log-k.csv`, `elements.csv` and `uncertainty.csv` were read once, from the text layer; `fetch.py --check` compares them with the typed tables, but nothing checks the temperatures of melting and boiling. No person has compared the tables with the report yet.

## Uncertainty

- The report gives an uncertainty only at 298.15 K. It is two times the standard deviation of the mean, for the Gibbs energy of formation between 0.1 kJ/mol (Cu2O, H2O) and 1.3 kJ/mol (Al2O3, Fe2O3). At a high temperature it is larger, and the report does not say how much.
- The Gibbs energy and log K of one row agree within their rounding, in three rows with a difference of one unit in the last place more.
- The heads of two pages of elements have another boiling point than the text of the same page: 1361.1 K against 1366.1 K for magnesium and 1080.2 K against 1180.2 K for zinc. The extract has the value of the text, and the tables of the oxides make their step at these temperatures.

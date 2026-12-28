# Citation

Richard A. Robie and Bruce S. Hemingway, *Thermodynamic Properties of Minerals and Related Substances at 298.15 K and 1 Bar (10^5 Pascals) Pressure and at Higher Temperatures*, U.S. Geological Survey Bulletin 2131, 1995. [pubs.usgs.gov/bul/2131/report.pdf](https://pubs.usgs.gov/bul/2131/report.pdf).

The book reference is `robie1995` in `refs/robie1995.yaml`.

## Files

| File | What it holds |
| --- | --- |
| `extract/minerals.csv` | Six minerals at 298.15 K and at each 100 K from 900 K to 1500 K, 48 rows |
| `extract/uncertainty.csv` | The Gibbs energy of formation at 298.15 K with the uncertainty of the report |
| `typed-again/minerals.csv` | The same 48 rows, read from the page images |
| `extract/pressure.csv` | Nine minerals for the pressures of Chapter 6, 62 rows from 298.15 K to 1100 K, diamond to 1500 K |
| `extract/volumes.csv` | The volume and the Gibbs energy of formation at 298.15 K with the uncertainties of the report, 14 minerals |
| `typed-again/pressure.csv` | The same 62 rows, read from the page images |

The columns of `minerals.csv`:

| Column | What it is |
| --- | --- |
| `mineral` | The name in the report. Bunsenite is nickel oxide, wustite is iron oxide with fewer iron ions than oxide ions |
| `formula` | The formula unit that the energies are for |
| `T_K` | Temperature in kelvin |
| `dfH_kJ_per_mol` | Enthalpy of formation from the elements in their stable form at this temperature, in kJ/mol |
| `dfG_kJ_per_mol` | Gibbs energy of formation at this temperature, in kJ/mol |
| `log10_Kf` | The decimal logarithm of the constant of formation that the report prints in the same row |

`pressure.csv` has the columns `mineral`, `formula`, `T_K`, `dfG_kJ_per_mol` and `log10_Kf` with the same meaning, and `S_J_per_mol_K`, the entropy in J/(mol K). `volumes.csv` has the volume in cm³/mol, `V_cm3_per_mol`, and the two uncertainties. Graphite is the stable form of carbon, so its Gibbs energy of formation is zero at each temperature, and it stands only in `volumes.csv`. So do almandine, pyrope, annite and phlogopite (with disordered aluminium and silicon), of which the chapter uses the volumes.

All values are for 1 bar. The pages of the tables in the report: wustite 190, hematite 192, magnetite 193, bunsenite 207, quartz 214, fayalite 332. The uncertainties stand on pages 16, 18 and 32. For the pressures: graphite 76, diamond 77, quartz 214, aragonite 267, calcite 268, kyanite 304, andalusite 305, sillimanite 306, grossular 316, anorthite 362; volumes and uncertainties on pages 5, 18, 25, 31, 33, 36 and 39. Fayalite melts at 1490 K, so its row for 1500 K is for the liquid. The report goes on with quartz up to 1700 K, although other forms of silica are more stable at high temperature.

## Two typings

`extract/minerals.csv` and `extract/pressure.csv` were taken from the text layer of the report by a program. `typed-again/minerals.csv` and `typed-again/pressure.csv` were read from the page images by a program that reads images. The two typings are the same in each number. `fetch.py --check` compares them, and it compares the Gibbs energy of each row with the logarithm beside it. No person has compared the tables with the report yet.

## Uncertainty

The report gives an uncertainty only at 298.15 K. It is two times the standard deviation of the mean, for the minerals of Chapter 10 between 0.4 kJ/mol (nickel oxide) and 2.1 kJ/mol (magnetite), and for those of Chapter 6 between 0.1 kJ/mol (diamond) and 3.2 kJ/mol (grossular). At a high temperature it is larger, and the report does not say how much.

Hematite and wustite stand with more temperatures in `data/P3/oxides`, from the same report.

# Citation

*Ten solvents and their numbers for heating*, a table made on 2026-12-23 from ten records of PubChem, National Library of Medicine (US), <https://pubchem.ncbi.nlm.nih.gov/compound/NUMBER>, with the numbers in the column `cid`. The book reference is `pubchem2026`. PubChem collects from other sources, and the table says which one each column is from.

## File

`extract/solvents.csv` has one row for each of ten solvents, in the order of the boiling points.

| Column | What it holds | Source in PubChem |
| --- | --- | --- |
| `name`, `cid`, `formula` | the name of this book, the number in PubChem, the formula | ours |
| `molar_mass_g_mol` | the molar mass in g/mol | computed from the atomic weights of `elements.yaml` |
| `boiling_C` | boiling point in °C at normal pressure | International Chemical Safety Cards, ILO and WHO |
| `flash_C` | flash point in °C, closed cup | the same cards |
| `ignition_card_C` | the temperature in °C at which the vapour catches fire in air by itself; for ether the card has a range | the same cards |
| `ignition_hsdb_C` | the same quantity from a second source | Hazardous Substances Data Bank |
| `vapour_pressure_kPa`, `vapour_pressure_at_C` | vapour pressure in kPa, and the temperature | the cards |
| `density_g_mL`, `density_at_C` | density in g/mL, and the temperature | PAC Chemical Database, U.S. Department of Energy |
| `heat_of_vaporization_kJ_mol`, `heat_of_vaporization_at_C` | heat of vaporization in kJ/mol, and the temperature | Hazardous Substances Data Bank |

## Uncertainty

- An empty cell means that the source has no value there. The card of dichloromethane has no flash point. This does not say that its vapour cannot burn: both sources give a temperature at which it catches fire by itself.
- The records give no uncertainty. Where two sources measure the same thing, they can be far apart. For 2-propanol the vapour catches fire by itself at 456 °C in one and at 399 °C in the other. The records do not say how each of them was measured.
- The temperatures of the columns are not all the same: the vapour pressure of toluene is for 25 °C, and that of the others for 20 °C. Four of the densities are for 25 °C.
- The heat of vaporization of diethyl ether is 89.80 cal/g at 30 °C in the source. It was changed with 4.184 J for a calorie.
- The heat of vaporization at 25 °C is larger than at the boiling point. Three records have both values, and there the difference is between 3 and 10 percent.
- A program took the values out of the records. No person has compared them yet.
- These are values of pure substances from a collection. For a bottle in a laboratory the data sheet of that bottle counts.

# The second table: layers with water

`extract/layers.csv` is for the lab `lab:dis-solvents` in Chapter 8 of F2. It has ten solvents and answers two questions: does the solvent make a layer with water, and is the layer above or below? Eight of them stand in the first table too. Anisole (7519) and chlorobenzene (7964) are new. The numbers come from the sections "Density" and "Solubility" of the same service, <https://pubchem.ncbi.nlm.nih.gov/>, read on 2026-12-23.

| Column | What it holds |
| --- | --- |
| `name`, `cid` | the name of this book, and the number in PubChem |
| `density_g_mL`, `density_at_C` | density in g/mL, and the temperature |
| `mixes_with_water` | `yes` when the page says "miscible with water", and `no` when it gives a solubility |
| `source_line` | the line of the page from which the density comes |

`fetch.py` looks for each of these lines in the pages again.

## Why two densities for one solvent

The lab compares the solvents with water at 20 °C, and four densities of the first table are for 25 °C. So this table has its own column. We took the line with four digits for 18 or 20 °C. Where the page has none, we took the line with three digits (hexane, toluene). For diethyl ether and dichloromethane the two tables differ in the fourth digit, because two depositors wrote two values.

- **Toluene.** The page has 0.8623 g/cu cm "at 20 °C" and the same 0.8623 "@25 °C" from two depositors. Both cannot be right, because a liquid gets less dense when it is warmed. A third depositor has 0.867 at 68 °F (20 °C), and this agrees with 0.8623 at 25 °C. We took 0.867.
- **Anisole** is for 18 °C, compared with water at 4 °C. In g/mL this changes the fifth digit only. The value for 20 °C is lower by about 0.002, which the lab does not use.

## Two readings

The numbers in `extract/layers.csv` were typed from the pages. Then a program read the density lines out of the saved pages, and `typed-again/layers.csv` has the table as it came from there. The two agreed for nine solvents. For toluene the program had taken the other line, and so we found the two values above. This row was then chosen by hand. No person has compared the table with the pages yet.

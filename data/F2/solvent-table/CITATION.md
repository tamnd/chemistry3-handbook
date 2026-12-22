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

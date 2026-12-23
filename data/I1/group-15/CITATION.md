# Citation

- D. D. Wagman, W. H. Evans, V. B. Parker, I. Halow, S. M. Bailey and R. H. Schumm, *Selected Values of Chemical Thermodynamic Properties: Tables for the First Thirty-Four Elements in the Standard Order of Arrangement*, National Bureau of Standards Technical Note 270-3, Washington, D.C., January 1968. doi:[10.6028/NBS.TN.270-3](https://doi.org/10.6028/NBS.TN.270-3)
- U.S. Geological Survey, *Mineral Commodity Summaries*, the sheet "Phosphate Rock" of 2000, 2005, 2010, 2011, 2015, 2020, 2021, 2023 and 2025.
- D. Cordell, *The Story of Phosphorus: Sustainability implications of global phosphorus scarcity for food security*, thesis, Linköping University, 2010, Figure 5-9 on page 91. <https://www.diva-portal.org/smash/get/diva2:291760/FULLTEXT01.pdf>

The book references are `wagman1968`, `usgsphosphate2025`, `usgsphosphate2000` and `cordell2010` in `refs/`.

## What it is

The numbers behind Chapter 9 of volume I1, "Nitrogen and Phosphorus": the bonds of nitrogen, phosphorus and arsenic, the heats of the oxides and the acids, the phosphate rock of the world, and the way of phosphorus from the mine to the plate.

## Files

| File | What it holds |
| --- | --- |
| `extract/heats.csv` | The printed page, the enthalpy and the Gibbs energy of formation at 25 °C in kcal/mol and, where the chapter needs it, the entropy in cal/(K mol) |
| `extract/phosphate-world.csv` | From nine sheets: the year of the sheet, the last year of production in it, the production and the reserves of the world, in thousand tonnes of rock |
| `extract/phosphate-countries.csv` | Production of 2024 and reserves of seven countries and the world, from the sheet of 2025 |
| `extract/flows.csv` | Twelve flows of phosphorus in the food of the world, in million tonnes of phosphorus a year, from the figure of the thesis |

## Uncertainty

- The Technical Note says that in general the uncertainty of a value is between 2 and 20 units of its last figure. For P4 in the gas, 14.08 kcal/mol, that is at most 0.2 kcal/mol, or 0.8 kJ/mol. The value of the ion H2PO4- has the correction of its Gibbs energy that part 8 of the series prints on page 113.
- The production of the last year in a sheet is an estimate. The sheets round the totals of the world. The word "reserves" means rock that could be mined at a profit at that time, so the number changes with prices and with new reports. In the sheet of 2011 the reserves of Morocco went from 5,700 to 50,000 million tonnes.
- The author of the thesis writes of "substantial uncertainty regarding some figures" in the flows.

## Who has read the numbers

One reader took the heats from the images of the pages, and the numbers of rock from the text of the sheets. The reader was a program. No person has compared the tables with the pages yet.

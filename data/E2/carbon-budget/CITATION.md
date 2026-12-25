# Citation

P. Friedlingstein and colleagues, *Global Carbon Budget 2025*, Earth System Science Data 18, 3211-3288 (2026), <https://doi.org/10.5194/essd-18-3211-2026>, tables 7 and 8 as the files `essd-18-3211-2026-t07.xlsx` and `essd-18-3211-2026-t08.xlsx` of the journal.

The book reference is `friedlingstein2026`.

## What it holds

`extract/by-decade.csv` has the means of ten years and the year 2024, in GtC a year. `extract/summed.csv` has the sums over long times, in GtC. One GtC is $10^{15}$ g of carbon, and it is 3.664 Gt of carbon dioxide. `fossil` and `land_use` go in, `air`, `sea` and `land` are where it went. `gap` is what is left when the outs are taken from the ins. The paper calls it the budget imbalance.

## Uncertainty

- The number after plus-minus is one standard deviation: about two of three times the true value should be inside.
- The growth in the air is measured. The fossil part is counted from fuel and cement. The land use, the sea and the land are estimates from models, and for the sea from measurements in the water too.
- The gap is no substance. It says how well the five rows fit together. In 2024 it is -1.7 GtC, larger than the land use of that year.
- All values are rounded, and the sums to 5 GtC. So the rows of a period do not give the gap to the last digit.

# Citation

- `extract/limits.csv`: U.S. Food and Drug Administration, "Appendix 4: Bacterial Pathogen Growth and Inactivation", Table A-1, in *Fish and Fishery Products Hazards and Controls Guidance*, fourth edition, April 2011, <https://www.fda.gov/media/80390/download>. Book reference `fdapathogen2011`.
- `extract/foods.csv`, rows `itg39`: U.S. Food and Drug Administration, "Water Activity (aw) in Foods", Inspection Technical Guide 39, 1984, <https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-technical-guides/water-activity-aw-foods>. Book reference `fdawater1984`.
- `extract/foods.csv`, rows `honeys`: M. Polatidou and colleagues, *Foods* 2025, 14, 1835, <https://doi.org/10.3390/foods14101835>, Table 1, means at 20 °C. Book reference `polatidou2025`.

## What it holds

- The lowest water activity at which a bacterium was seen to grow. The agency says that these are the extreme limits among its references, that table salt was used to lower the water activity, and that the values may not fit the conditions of a food.
- The water activity of twelve foods.

The numbers were typed by hand. `fetch.py DIR` gets the two files of the agency and looks for each number in their text.

## Uncertainty

- Other tables print other limits. For *Staphylococcus aureus* one finds 0.83 here and 0.86 in an encyclopedia.
- Each food is one value for one sample or recipe. For salami one finds 0.82 here and 0.87 in an encyclopedia.
- The limits replace no rule, and no food becomes safe by standing under one of them in a table.

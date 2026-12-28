# Citation

- Wikipedia, "Cooking with alcohol", section "Alcohol in finished food", https://en.wikipedia.org/wiki/Cooking_with_alcohol, read on 2026-12-28 in the version 1383489917. The book reference is `wikipediacookingalcohol2026`.
- The page names two origins, and nobody opened them for this folder. One is J. Augustin and others, "Alcohol Retention in Food Preparation", *Journal of the American Dietetic Association* 92, 486-488 (1992), https://doi.org/10.1016/S0002-8223(21)00661-1 (`augustin1992`). The other is the USDA Table of Nutrient Retention Factors, Release 6 (2007).

## Files

- `extract/retained.csv`: ten ways to treat a dish with alcohol, and the share of the alcohol that stays, in percent of what was put in. `hours` is empty where the page gives no time. 0.417 h is 25 minutes. `stirred_in` is empty where the page does not say it.

`python3 -I fetch.py DIR` gets the page, looks for the ten numbers and keeps the part of the text with them as `retained.txt`. No second person has read the table.

## Uncertainty

The page gives no uncertainty. The numbers are rounded to 5 percent. The study measured a few dishes, and the size of the pot, the amount of liquid, the lid and the heat change the result. The numbers say nothing about a dish of a reader, and no advice follows from them.

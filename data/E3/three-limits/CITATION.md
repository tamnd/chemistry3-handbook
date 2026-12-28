# Citation

`extract/limits.csv`: U.S. Food and Drug Administration, "Appendix 4: Bacterial Pathogen Growth and Inactivation", Table A-1, in *Fish and Fishery Products Hazards and Controls Guidance*, fourth edition, April 2011, <https://www.fda.gov/media/80390/download>. Book reference `fdapathogen2011`.

## What it holds

For fourteen bacteria or groups of bacteria the lowest water activity, the lowest pH, and the lowest and the highest temperature at which growth was seen, one condition at a time. The lowest water activities are the same as in `data/E3/growth-limits`, which Chapter 1 uses.

The numbers were typed by hand. `fetch.py DIR` gets the file of the agency and looks for the numbers in its text.

## Uncertainty

- The agency calls the values the extreme limits among its references, and says that they may not fit the conditions of a food.
- Each limit belongs to conditions that are good in every other respect. Two or three poor conditions together stop growth earlier, and the table does not say when.
- *Bacillus cereus* and *Clostridium botulinum* come as spores. A spore that cannot grow is still alive.
- Other tables print other limits. The limits replace no rule, and no food becomes safe by standing outside of them.

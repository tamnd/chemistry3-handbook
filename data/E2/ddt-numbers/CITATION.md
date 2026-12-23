# Citation

Agency for Toxic Substances and Disease Registry, toxicological profiles, <https://www.atsdr.cdc.gov/toxprofiles/>:

| File | Substance | Date on the title page | Book reference |
| --- | --- | --- | --- |
| tp35 | DDT, DDE and DDD | April 2022 | `atsdrddt2022` |
| tp21 | acetone, which we call propanone | June 2022 | `atsdracetone2022` |
| tp115 | phenol | September 2008 | `atsdrphenol2008` |
| tp3 | benzene, a draft for public comment | October 2024 | `atsdrbenzene2024` |
| tp67 | naphthalene and two relatives | April 2025 | `atsdrnaphthalene2025` |
| tp18 | tetrachloroethylene, which we call tetrachloroethene | June 2019 | `atsdrtetrachloroethylene2019` |
| tp90 | hexachlorobenzene | August 2015 | `atsdrhexachlorobenzene2015` |

## What it holds

- `extract/fat-and-soil.csv`: for seven substances the logarithm of the octanol-water ratio, and the lowest and the highest logarithm of the constant for organic carbon, in L/kg. Where a profile gives one value, both columns have it.
- `extract/how-long.csv`: how long DDT lasts, in days. A column that is empty means "longer than the first number". 150 years are written as 54,786 days, and 37 hours as 1.54 days.

The numbers were typed by hand. `fetch.py DIR` gets the seven files and looks for each number in their text.

## How sure it is

- The profiles collect values from many papers. Some are measured, and some are computed from the structure of the molecule. The value of propanone for organic carbon is an estimate.
- For hexachlorobenzene the profile prints 6.08, 5.22 and 3.59. The largest is 300 times the smallest.
- The half-lives in soil are the time until half of the DDT *and its products* had gone from the field, by reaction or into the air. The second half takes longer than the first. A second place of the same profile gives 22 to 327 days for 13 countries. We took 22 to 365 days, from the longer passage about the study.
- The 37 hours in air are computed from a rate constant that is itself an estimate, and they are for the vapour. The profile says that DDT on particles lasts longer.

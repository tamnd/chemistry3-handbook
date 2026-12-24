# Citation

NOAA Global Monitoring Laboratory, two pages, read on 2026-12-24:

| Reference in `refs/` | What we took | Where |
| --- | --- | --- |
| `noaach42026` | the growth of methane in each year from 1984 to 2025, with its uncertainty | X. Lan, K. W. Thoning and E. J. Dlugokencky, *Trends in globally-averaged CH4, N2O, and SF6*, version 2026-12, <https://doi.org/10.15138/P8XG-AA10>, <https://gml.noaa.gov/ccgg/trends_ch4/>, last updated on 16 December 2026 |
| `noaaaggi2026` | the means of 2025, the amounts of 1750, and the forcing of each year from 1979 to 2025 | *The NOAA Annual Greenhouse Gas Index*, <https://gml.noaa.gov/aggi/>, updated in the fall of 2026, Table 2 and the text |

## What was measured

Air is filled into flasks about once a week at places by the sea that are far from towns. One laboratory measures all flasks. A mean over the earth is computed from the places by their latitude. All amounts are shares of the molecules of dry air.

## Files

| File | What it holds |
| --- | --- |
| `extract/methane-growth.csv` | the growth from 1 January to 31 December of each year, in ppb, and its uncertainty |
| `extract/amounts.csv` | carbon dioxide, methane and nitrous oxide: the amount of 1750 that the page uses, the mean of 2025 and its uncertainty |
| `extract/forcing.csv` | Table 2 of the index: the forcing of three gases and three groups of gases, their sum, the amount of carbon dioxide with the same forcing, and the index |
| `typed-again/methane-growth.csv` | the second reading of the growth |

## What is measured and what is calculated

The amounts of 2025 are measured. The amounts of 1750 come from air in old ice. The forcing is *calculated* from the amounts, with formulas that the page prints.

## Two readings

The growth of methane was typed once by hand and read once by a program. The same agent did both, so this check is weaker than two separate readers. The forcing was read by a program only, and `fetch.py --check` tests that the gases add up to the sum of each year.

## Uncertainty

- The last year is preliminary. The laboratory can correct it when more flasks and new standards are measured.
- Our mean of 1830 ppb of methane for 2010 to 2019 is computed backward from the mean of 2025 with the growth of each year. The page prints the monthly means as a file, but that file lies in a folder that is closed to programs.
- `SHA256SUMS` has the sums of the two pages as we read them. The pages change, so a new download has other sums.

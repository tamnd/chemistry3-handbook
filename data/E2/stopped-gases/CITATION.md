# Citation

U.S. Environmental Protection Agency, *Climate Change Indicators: Atmospheric Concentrations of Greenhouse Gases*, Figure 4, web update of July 2022. File read on 24 December 2026: <https://www.epa.gov/system/files/other-files/2022-07/ghg-concentrations_fig-4.csv>. The file names AGAGE, NOAA and Rigby (2017) as its sources. The book reference is `epahalogen2022` in `refs/epahalogen2022.yaml`.

## What was measured

Stations far from towns take air all day and measure the gases with chlorine and fluorine in it. The file has one value for each month, a mean of the whole earth. We took the mean of each year with at least ten months of both gases.

| File | What it holds |
| --- | --- |
| `extract/yearly.csv` | for each year from 1979 to 2019: how many molecules of CFC-12 ($\ce{CCl2F2}$) and of 1,1,1-trichloroethane ($\ce{CH3CCl3}$, also called methyl chloroform) are in a million million molecules of air (ppt) |

## Uncertainty

- The file gives no uncertainty. The scatter of the months around a smooth line is about 1 ppt or less for both gases after 1985.
- CFC-12 ends in March 2020 in this file, so the last full year is 2019. The page of the agency that showed the figure did not answer on the day when we read the file.

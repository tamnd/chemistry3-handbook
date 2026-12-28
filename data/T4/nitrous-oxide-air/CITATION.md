# Citation

Our World in Data, *Concentration of nitrous oxide in the atmosphere*, <https://ourworldindata.org/grapher/nitrous-oxide-long>, read on 2026-12-28. From 2001 on the numbers are those of the NOAA Global Monitoring Laboratory, *Trends in Atmospheric Nitrous Oxide*. The book reference is `owidnitrousoxide2026`.

## What it is

The mean share of nitrous oxide in the air of the whole world for each year from 2001 to 2025, in parts per billion. It is the source of the graph "The slow climb" in Chapter 5 of volume T4, "Nitric Acid and Fertilizer".

## Files

| File | What it holds |
| --- | --- |
| `extract/air.csv` | Year; molecules of nitrous oxide among a billion molecules of dry air, as a mean of the year |

## What to know before you use it

- The chart goes back 800,000 years with air from old ice. These rows come from other laboratories and are left out here.
- The table has as many digits as the chart gives. Only one digit after the point has a meaning.

## Uncertainty

- The chart gives no error. A paper that uses the same measurements says less than 1 ppb for the mean of a year (`tian2024` in `refs/`), so the rise of 22 ppb is far larger than the error.

## Who has read the numbers

A program copied them from the chart, and `fetch.py` compares every cell with a new download. Nobody has compared the chart with the table of the laboratory.

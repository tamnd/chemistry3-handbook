# Citation

| File | Source | Book reference |
| --- | --- | --- |
| `extract/lead-use.csv` | J. L. Sznopek, "Drivers of U.S. Mineral Demand", U.S. Geological Survey, Open-File Report 2006-1025 (2006), Table 3, <https://pubs.usgs.gov/of/2006/1025/2006-1025.pdf> | `sznopek2006` |
| `extract/office.csv` | U.S. Environmental Protection Agency, press release of 29 January 1996 | `epa1996` |
| `extract/limits.csv` | U.S. Environmental Protection Agency, press releases of 28 November 1973, 4 March 1985 and 29 January 1996 | `epalead1973`, `epalead1985`, `epa1996` |

## What the columns hold

| File | Column | What it holds |
| --- | --- | --- |
| `lead-use.csv` | `petrol_t` | Lead in additives of petrol in one year, in tonnes. Empty where the table has "NA" |
| | `batteries_t` | Lead in storage batteries for transport in one year, in tonnes |
| `office.csv` | `petrol_short_tons` | Lead in petrol, in short tons of 907 kg |
| | `sign` | The word that stands before the number in the press release |
| `limits.csv` | `grams_per_gallon` | The limit from this day on, for a U.S. gallon of 3.785 L |
| | `counted_over` | Whether the mean is taken over all petrol or over petrol with lead |

## Uncertainty

- The report gives no uncertainty. It takes its numbers from a collection of 2004 by Kelly and Matos, which we did not open.
- There is one point for each fifth year. A date that is read off between two points can be wrong by a year.
- The two sources do not count the same thing. The office counts petrol, and the survey counts transport.
- The limit of 1996 is a ban for road vehicles. Petrol with lead could still be sold for aircraft, racing cars, farm machines and boats.

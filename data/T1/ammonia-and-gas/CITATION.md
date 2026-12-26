# Citation

- **Ammonia, and gas in the United States.** U.S. Geological Survey, "Nitrogen (Fixed), Ammonia", in *Mineral Commodity Summaries*, the issues of 2020 to 2026, <https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-nitrogen.pdf> and the same address with the other years, read on 2026-12-24. The references of the book are `usgsnitrogen2020` to `usgsnitrogen2026` in `refs/`.
- **Gas in the European Union.** Eurostat, "Gas prices for non-household consumers, half-yearly data", table `nrg_pc_203`, <https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_pc_203>, data of 19 October 2026, read on 2026-12-24. The reference of the book is `eurostatgas2026`.

## File

`extract/ammonia-and-gas.csv` has one row for each year from 2015 to 2025.

| Column | What it holds |
| --- | --- |
| `ammonia_us_usd_per_short_ton` | average price of ammonia at the coast of the Gulf of Mexico, dollars for a short ton of 907.18 kg |
| `gas_us_usd_per_million_btu` | natural gas at the Henry Hub, dollars for a million British thermal units (1.055 GJ), "an average of about" |
| `gas_eu_first_half_eur_per_GJ` | natural gas for users of 4,000,000 GJ or more in a year, 27 countries of the European Union, January to June, euros for a gigajoule |
| `gas_eu_second_half_eur_per_GJ` | the same from July to December |

## Where each number stands

- Ammonia: 2015 to 2018 in the issue of 2020, 2019 in the issue of 2024, 2020 in the issue of 2025, 2021 to 2025 in the issue of 2026. We took the newest issue that we have for each year.
- Gas in the United States: in the text under "Events, Trends, and Issues" of the issue that follows the year. These sentences were written before the year was over. For 2015 to 2018 we did not read the issues, so the cells are empty.

## Uncertainty

- The price of ammonia for 2025 is an estimate of the source.
- The prices of gas in the United States are estimates for "most of the year". They have three digits at most.
- The two prices of gas are not the same kind of price. One is a price at a trading place. The other one is what large users paid, with the network and without taxes, and it holds long contracts and short ones.
- Both count the gas by its gross calorific value: Eurostat says so, and it is the custom of the trade at the Henry Hub.
- No price is corrected for inflation.
- `SHA256SUMS` has the reports and the table of Eurostat as we read them on 2026-12-24. Eurostat adds each new half year to its table, so a later download has another checksum. `fetch.py` compares the numbers and not the file.

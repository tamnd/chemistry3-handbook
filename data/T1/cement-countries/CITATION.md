# Citation

Two sources, side by side for one year.

- Robbie M. Andrew, "Global CO2 emissions from cement production", Zenodo, version 260830 of 30 August 2026. doi:[10.5281/zenodo.22178444](https://doi.org/10.5281/zenodo.22178444). The file is "0. GCP-CEM.csv", and `SHA256SUMS` has it as `GCP-CEM.csv`. The book reference is `andrew2026`. The method is in "Global CO2 emissions from cement production, 1928-2018", *Earth System Science Data* **11**, 1675-1710 (2019), doi:[10.5194/essd-11-1675-2019](https://doi.org/10.5194/essd-11-1675-2019), book reference `andrew2019`.
- U.S. Geological Survey, "Cement", in *Mineral Commodity Summaries 2025*, <https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-cement.pdf>, the column "2024e" of the table of the world. The book reference is `usgscement2025`.

## Files

`extract/cement-2024.csv`: the code and the name of the country, the cement made in 2024 in million tonnes, and the carbon dioxide from the stone in 2024 in million tonnes. The last row is the world. Its second number is the sum of all countries of the data set.

An AI agent read the cement from the report and wrote it into `fetch.py`. No person has compared it with the report.

## Uncertainty

- All numbers of the cement for 2024 are estimates of the Survey, as the letter e says, and they are rounded to two or three digits.
- The carbon dioxide is computed, not measured. Where a country publishes its clinker, it comes from the clinker. Elsewhere it is an estimate from the cement. The author changes older years in later versions.
- The two columns were not made for each other. A country can sell clinker or buy it, and then the gas is counted in one country and the cement in another. For Egypt, Saudi Arabia and Turkey the two numbers would need more clinker than cement, and for Iran just as much or a little more.

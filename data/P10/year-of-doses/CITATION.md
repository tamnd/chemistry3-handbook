# Citation

US Environmental Protection Agency, *Radiation Sources and Doses*, two pictures of the page: the parts of the yearly dose of a mean person in the United States (from Report 160 of the National Council on Radiation Protection and Measurements), and a scale of doses. Read on 28 December 2026. <https://www.epa.gov/radiation/radiation-sources-and-doses>

The book reference is `epadose2026` in `refs/epadose2026.yaml`.

## What the numbers are

- `extract/year.csv`: eleven parts of the mean effective dose of one person in one year, in millisievert. The column `group` is ours: nature, medicine, other. The parts add up to 6.248 mSv; the page says 6.2.
- `extract/single.csv`: seven doses of the second picture, each with its time.

We typed the numbers from the pictures, because the page has no table.

## Uncertainty

The page gives none. The parts are means over all people of the country, also over those who had no examination in the year. The report behind the picture used data from about 2006. No single person has this dose, and radon differs from house to house.

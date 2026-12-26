# Citation

Francine Laden, Joel Schwartz, Frank E. Speizer and Douglas W. Dockery, "Reduction in Fine Particulate Air Pollution and Mortality: Extended Follow-up of the Harvard Six Cities Study", *American Journal of Respiratory and Critical Care Medicine* 173 (2006) 667 to 672, doi:10.1164/rccm.200503-443OC, Tables 1 and 2, read on 24 December 2026 at <https://pmc.ncbi.nlm.nih.gov/articles/PMC2662950/>.

The book reference is `laden2006` in `refs/laden2006.yaml`.

## What was measured

From 1974 on, 8096 adults in six cities were asked about their life and followed over the years. `extract/cities.csv` has one row for each city and period:

| Column | What it holds |
| --- | --- |
| `person_years` | the years of life of all participants in this period, added up |
| `deaths` | how many of them died in it |
| `deaths_per_1000` | deaths in 1000 years of life, without any correction |
| `PM25_ug_m3` | mean of the fine particles, of 1980 to 1985 for the first period, and an estimate for 1990 to 1998 |
| `rate_ratio`, `low`, `high` | the death rate against Portage in the same period, corrected for age, sex, smoking, school and weight, with its 95 percent interval |

## Uncertainty

- `low` and `high` are the borders of the 95 percent interval of the ratio. In the first period only the interval of Steubenville lies wholly above 1.
- For the second period the fine particles are partly computed from the view and from coarser particles.
- Six cities are six points. What else differs between them, the correction can take away only as far as somebody asked for it.

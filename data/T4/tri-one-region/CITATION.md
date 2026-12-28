# Citation

- U.S. Environmental Protection Agency, *Toxics Release Inventory, Basic Data Files, Louisiana, reporting year 2024*, <https://www.epa.gov/toxics-release-inventory-tri-program>. The file was read from <https://data.epa.gov/efservice/downloads/tri/mv_tri_basic_download/2024_LA/csv>.

The book reference is `epatribasic2024` in `refs/`.

## What it is

The numbers behind the lab "One region in the public record" of Chapter 14 of volume T4, "Living Beside a Plant". The source has one row for each substance of each plant. We added the rows up for each parish, which is the name of a county in Louisiana. The table holds no name of a firm, no address and no place on a map.

## Files

| File | What it holds |
| --- | --- |
| `extract/parishes-2024.csv` | Parish; how many plants reported; how many substances and groups of substances they named; tonnes to air, to water, and all releases on the site itself, in the year 2024 |

## Uncertainty

- The plants report these amounts themselves. Many of them are estimates and not measurements. The agency says so on its own page.
- Not every plant has to report. Small plants, many kinds of business, cars and farms are missing. Eight of the 64 parishes have no report, and this does not say that nothing was released there.
- A tonne of one substance is not a tonne of another. The sum adds up harmless and harmful substances alike, so it is no measure of danger.
- "On site" also holds what was put into the ground, for example into deep wells and landfills. So it is more than air and water together.
- A plant may correct its report later. Then the file changes, and `fetch.py` says so.

## Who has read the numbers

A program added them up, and `fetch.py` adds them up again. Nobody has compared them with single reports by eye.

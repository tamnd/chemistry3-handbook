# Citation

"eGRID Summary Data", eGRID2023, revision 2, by the Environmental Protection Agency of the United States, <https://www.epa.gov/egrid/summary-data>. We read the page on 2026-12-27. It was last changed on 20 May 2026. The names of the regions come from the page "Power Profiler" of the same agency, <https://www.epa.gov/egrid/power-profiler>. The book reference is `egrid2023` in `refs/`.

## Files

| File | What it holds |
| --- | --- |
| `extract/grids-2023.csv` | 27 regions of the grid and the whole country, for the year 2023. `region`: the code of the agency, such as CAMX for California, NYUP for upstate New York, HIOA for Oahu in Hawaii and PRMS for Puerto Rico. `co2e_lb_per_mwh`: pounds of carbon dioxide equivalent for one megawatt hour, as printed. `co2e_kg_per_kwh`: the same in kilograms for one kilowatt hour, computed by us with 0.45359237 kg for a pound |

The rates are at the power stations. What is lost on the way to the socket is not in them, and neither is the winning of the fuel. The page changes when the agency corrects a number, so `SHA256SUMS` has the hash of our table and not of the page.

## Uncertainty

The page gives none. Large power stations measure their gas in the chimney or compute it from the fuel, and the agency adds them up.

An AI agent of this project made the table with the program. No person has compared it with the source.

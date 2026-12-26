# Citation

Deutscher Wetterdienst, Climate Data Center (CDC), "Hourly station observations of soil temperature for Germany", folder `recent`, <https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/hourly/soil_temperature/recent/>, read on 2026-12-26. The book reference is `dwdsoil2026` in `refs/`.

The station is Potsdam (number 3987, 81 m above the sea). Its thermometers in the ground are electric (Pt 100) at the depths 5, 10, 20, 50 and 100 cm.

## Files

`extract/day.csv` has 24 rows, one for each hour of 3 August 2026. `extract/months.csv` has 12 rows, from December 2025 to November 2026.

| Column | Name in the source | What it holds |
| --- | --- | --- |
| `hour_utc` | `MESS_DATUM` | the hour, in UTC; the clocks in Germany showed two hours more |
| `month`, `hours` | | the month, and how many hourly values are in its mean |
| `T_5cm_C` to `T_100cm_C` | `V_TE005` to `V_TE100` | temperature of the ground in °C at this depth |

## How the day was chosen

We looked for a summer day with a large and even swing at 5 cm. So this day is an example and not an average.

## Uncertainty

- The control of the values in the folder `recent` is not finished, so a number can still change.
- The numbers have one decimal. The swing at 50 cm on that day is about 1 K, and it contains a slow warming from one day to the next.
- The ground is not one material. Its upper layer dries in summer, and dry ground leads heat less well.
- The folder `recent` keeps about 550 days. Later the same hours are in the folder `historical` beside it. The archive of `recent` changes each day, so a later download has another checksum. `fetch.py` compares the numbers and not the archive.

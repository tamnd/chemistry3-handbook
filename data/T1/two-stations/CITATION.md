# Citation

Deutscher Wetterdienst, Climate Data Center (CDC), "Hourly station observations of moisture for Germany", folder `recent`, <https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/hourly/moisture/recent/>, read on 2026-12-24. The book reference is `dwdcdc2026` in `refs/`.

The stations are Potsdam (number 3987, 81 m above the sea) and Warnemünde (number 4271, on the coast of the Baltic Sea). The day is 12 August 2026.

## File

`extract/two-stations.csv` has 48 rows, one for each hour and station.

| Column | Name in the source | What it holds |
| --- | --- | --- |
| `hour_utc` | `MESS_DATUM` | the hour, in UTC; the clocks in Germany showed two hours more |
| `temperature_C` | `TT_STD` | temperature of the air, 2 m above the ground |
| `relative_humidity_percent` | `RF_STD` | relative humidity |
| `vapour_pressure_hPa` | `VP_STD` | partial pressure of the water vapour, computed by the weather service from the readings |
| `dew_point_C` | `TD_STD` | dew point |
| `pressure_hPa` | `P_STD` | pressure of the air at the station |

## How the day was chosen

We looked for a summer day on which the relative humidity inland falls to a third while the water in the air changes little. So this day is an example and not an average.

## Uncertainty

- Each row has the quality mark 3, which means "automatic control and correction". The service writes that the control of the recent values is not finished, so a number can still change.
- The numbers have one decimal. The vapour pressure is rounded to 0.1 hPa, which is about 0.06 g of water for each kilogram of dry air.
- The folder `recent` keeps about 500 days. Later the same day is in the folder `historical` beside it, and the archives there have other names. The archives of `recent` change each day. `SHA256SUMS` has the two that we read, as they were on 2026-12-24, so a later download has another checksum. `fetch.py` compares the numbers of the day and not the archives.

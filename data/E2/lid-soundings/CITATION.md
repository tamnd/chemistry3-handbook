# Citation

National Centers for Environmental Information of NOAA, *Integrated Global Radiosonde Archive (IGRA)*, version 2.2, file `USM00072572-data.txt.zip`, read on 24 December 2026. <https://www.ncei.noaa.gov/products/weather-balloon/integrated-global-radiosonde-archive>

The book reference is `igra2026` in `refs/igra2026.yaml`.

## What was measured

A weather balloon rises twice a day from the airport of Salt Lake City, 40.8° N, 112.0° W, 1289 m above the sea. We took two ascents at 12 h UTC, which is five o'clock in the morning there:

- `extract/with-a-lid.csv`: 6 December 2024. The mean of fine particles at the station Hawthorne was 34 µg/m³ on that day (`data/E2/street-hours`).
- `extract/without-a-lid.csv`: 10 December 2024, four days later, with 4 µg/m³.

The columns are those of `data/E2/balloon-soundings`: `kind`, `pressure_hPa`, `height_m` above the sea, `temperature_C`.

## Uncertainty

- The archive gives no uncertainty for a single number.
- The airport lies about 9 km west of the station that measures the air. The lid spreads over the whole valley, and yet the two places need not have the same air.
- Two mornings show what a lid is. They do not show how often one comes.

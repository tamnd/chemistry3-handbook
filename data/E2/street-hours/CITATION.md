# Citation

U.S. Environmental Protection Agency, *Air Quality System Data Mart, AirData*, hourly files of 2024, read on 24 December 2026. <https://aqs.epa.gov/aqsweb/airdata/download_files.html>

The book reference is `epaairdata2026` in `refs/epaairdata2026.yaml`.

## What was measured

Three public stations with the same four instruments wrote down a number each hour of the year 2024:

- `extract/salt-lake-city.csv`: Hawthorne, Utah, 40.736° N, 111.872° W (AQS site 49-035-3006).
- `extract/los-angeles.csv`: North Main Street, California, 34.067° N, 118.227° W (06-037-1103).
- `extract/riverside.csv`: Rubidoux, California, 34.000° N, 117.416° W (06-065-8001), 75 km to the east of Los Angeles.

| Column | What it holds |
| --- | --- |
| `hour` | the hour that begins then, in the *standard time* of the place, also in summer, when the clocks show an hour more |
| `NO_ppb` | nitrogen monoxide, by the light of its reaction with ozone |
| `NO2_ppb` | nitrogen dioxide, by the light that it takes away |
| `O3_ppb` | ozone, by the ultraviolet light that it takes away |
| `PM25_ug_m3` | fine particles with a diameter of up to 2.5 µm, by the rays that a filter with dust holds back |

`nan` stands where the station gave no number, mostly because an instrument was tested.

## Uncertainty

- The files give a detection limit and no uncertainty: 0.05 ppb for NO, 0.04 and 0.1 ppb for $\ce{NO2}$, 5 ppb for ozone, 5 and 2 µg/m³ for the fine particles.
- Numbers below zero are kept as the station gave them. An instrument scatters around zero when nothing is there. The one for NO in Salt Lake City stands at about -0.1 to -0.2 ppb in summer nights.
- At Salt Lake City the station marked the fine particles of 20 days in July and of 3 days in October as "wildfire". They are in the table.
- A station speaks for its street. The next street may have other air.
- At each station several instruments measure the same gas. We took those for $\ce{NO2}$ that see the gas itself, and not those that also count other compounds of nitrogen.

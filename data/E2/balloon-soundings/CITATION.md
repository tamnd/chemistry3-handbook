# Citation

National Centers for Environmental Information of NOAA, *Integrated Global Radiosonde Archive (IGRA)*, version 2.2, files `USM00091285-data-beg2026.txt.zip` and `USM00070026-data-beg2026.txt.zip`, read on 24 December 2026. <https://www.ncei.noaa.gov/products/weather-balloon/integrated-global-radiosonde-archive>

The book reference is `igra2026` in `refs/igra2026.yaml`.

## What was measured

A weather balloon carries a small box upwards. The box measures the pressure, the temperature and the moisture, and it sends the numbers to the ground by radio. The archive collects such ascents from the whole world. We took two of them from one moment, 1 July 2026 at 00 h UTC:

- `extract/hilo.csv`: Hilo on the island Hawaii, 19.7° N, 155.1° W, 11 m above the sea, station `USM00091285`. In Hilo it was two o'clock in the afternoon of 30 June. The box went up to 35.2 km.
- `extract/utqiagvik.csv`: Utqiaġvik in Alaska, called Barrow in the archive, 71.3° N, 156.8° W, 12 m above the sea, station `USM00070026`. The last level is at 27.2 km.

| Column | What it holds |
| --- | --- |
| `kind` | `ground`, `standard` for a round pressure, `tropopause` as marked in the archive, `other` for all levels between |
| `pressure_hPa` | the pressure |
| `height_m` | the height above the sea (geopotential height), `nan` where the archive has none |
| `temperature_C` | the temperature of the air |

## Uncertainty

- The archive gives no uncertainty for a single number.
- **The heights are no test of the barometric law.** In many ascents the height is itself computed from pressure, temperature and moisture with this law. `fetch.py` does it again, slice by slice for dry air, and comes within 0.8 percent over Hilo and 0.3 percent over Utqiaġvik.
- It is one moment. The next day has other numbers, and the border of the two layers moves by kilometres.

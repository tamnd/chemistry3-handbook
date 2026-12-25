# Citation

NASA Goddard Space Flight Center, *NASA Ozone Watch*, read on 24 December 2026. <https://ozonewatch.gsfc.nasa.gov>

The page asks for this credit: "Please credit all material to NASA Ozone Watch". The book reference is `nasaozonewatch2026` in `refs/nasaozonewatch2026.yaml`.

## What was measured

Satellites have looked down on the earth since late 1978 and compared the ultraviolet light that comes back at several wavelengths. From it one computes how much ozone stands over each place. The instruments are TOMS, OMI and OMPS, one after the other. Where a day or a place is missing, NASA fills the gap from a computer model of the weather that is fed with measurements (MERRA, MERRA-2, GEOS FP). It says that the filled values serve for the area of the hole and never for the lowest value.

| File | What it holds |
| --- | --- |
| `extract/hole-by-year.csv` | for each year from 1979 to 2025: the mean area with less than 220 DU from 7 September to 13 October, in million square kilometres, and the mean of the lowest value of each day from 21 September to 16 October, in DU. 1995 is missing, because no satellite measured then |
| `extract/belts-by-year.csv` | the mean ozone of a year over the whole earth and over seven belts between two latitudes, in DU. 1994 to 1996 are missing |
| `extract/south-2024.csv` | for each day of 2024: the lowest ozone over the southern half of the earth, and its mean over the years 1979 to 2025. Beside it the lowest temperature between 50 and 90 degrees south, at a pressure of 50 hPa (about 20 km high), and its mean |
| `extract/north-2024-2025.csv` | the lowest temperature between 50 and 90 degrees north at 50 hPa, for each day from 1 July 2024 to 30 June 2025, and its mean over the winters since 1978 |

## Uncertainty

- NASA gives no uncertainty for a single number.
- The numbers of the hole for one year depend on the weather over the pole. A difference between two years says little about the chlorine.
- The temperatures come from the weather model, which is fed with balloons and satellites. They are not the reading of one thermometer.
- The seven belts, weighted with their areas, give the mean of the whole earth to better than 0.1 percent. `fetch.py` checks it.
- 29 February is left out in the files of NASA.

# Citation

- J. E. Dore, A. White and D. Karl, *Hawaii Ocean Time-series (HOT) Carbon Dioxide*, Zenodo, 2025. doi:[10.5281/zenodo.15060931](https://doi.org/10.5281/zenodo.15060931). The file `HOT_surface_CO2.txt`, last updated on 1 December 2024.
- The authors ask that a user cites the file as adapted from J. E. Dore, R. Lukas, D. W. Sadler, M. J. Church and D. M. Karl, "Physical and biogeochemical modulation of ocean acidification in the central North Pacific", *Proceedings of the National Academy of Sciences* 106, 12235-12240 (2009). doi:[10.1073/pnas.0906044106](https://doi.org/10.1073/pnas.0906044106).
- A. E. White, D. M. Karl and others, *Niskin bottle water samples and associated CTD measurements from the Hawaii Ocean Time-Series cruises*, BCO-DMO, version 3. doi:[10.26008/1912/bco-dmo.3773.3](https://doi.org/10.26008/1912/bco-dmo.3773.3). The bottles of cruise 348.

The book references are `dore2025`, `dore2009` and `hotbottles2025` in `refs/`.

## What was measured

About ten times a year a ship goes to Station ALOHA, 22 deg 45 min N and 158 deg W, north of Oahu. Bottles on a wire close at a chosen depth. In the laboratory the water of each bottle gets an acid. The carbon dioxide that comes out is counted with a coulometer: this is the total carbon. A titration with acid gives the alkalinity.

## Files

`extract/surface.csv` has a row for each of the 339 cruises from October 1988 to December 2023 that has both numbers. Each value is the mean of the bottles between 0 and 30 dbar.

| Column | What it holds |
| --- | --- |
| `cruise`, `date`, `year` | Number of the cruise, its middle day, and this day as a part of the year |
| `temperature_c`, `salinity` | Measured in the sea at the time when the bottle closed |
| `total_carbon`, `alkalinity` | Measured, in micromole per kilogram of sea water |
| `ph` | Computed from the two, total scale, at the temperature of the sea |
| `ph_measured` | Measured with a dye at 25 degrees and moved to the temperature of the sea; `nan` where there is none |
| `pco2_uatm`, `free_co2`, `carbonate`, `omega_aragonite` | Computed from total carbon and alkalinity, in microatmosphere, micromole per kilogram (two columns), and without a unit |

`extract/profile.csv` has the 15 bottles of cruise 348 at Station ALOHA, 28 and 29 December 2023, from 5.9 to 4498.3 dbar, with both numbers measured. One dbar is about one metre of depth.

## Uncertainty

- The files give no uncertainty for a single value. The scatter of the pH about a straight line is 0.014, and most of it is the change of the seasons.
- `ph` in the surface file is not a reading. The authors compute it with the constants of Mehrbach in the form of Dickson and Millero (1987) and the boron of Uppström (1974). On the 244 cruises with a measured pH the two differ by 0.0003 as a mean.
- Nine cruises have no row, because one of the two numbers is missing.
- `fetch.py` checks the five slopes and the means of the first and the last ten cruises that Chapter 13 of P2 prints.

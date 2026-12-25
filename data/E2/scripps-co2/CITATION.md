# Citation

Scripps CO2 Program, Scripps Institution of Oceanography, University of California San Diego, <https://scrippsco2.ucsd.edu>. Files `monthly_in_situ_co2_mlo.csv` (archive of 7 December 2026), `monthly_flask_co2_spo.csv` (archive of 9 November 2026) and `merged_ice_core_yearly.csv`.

The program asks for this citation: C. D. Keeling, S. C. Piper, R. B. Bacastow, M. Wahlen, T. P. Whorf, M. Heimann and H. A. Meijer, *Exchanges of atmospheric CO2 and 13CO2 with the terrestrial biosphere and oceans from 1978 to 2000. I. Global aspects*, SIO Reference Series 01-06, Scripps Institution of Oceanography, San Diego, 88 pages, 2001.

The years before 1959 are from ice of Law Dome, Antarctica: D. M. Etheridge and colleagues, Journal of Geophysical Research 101, 4115-4128 (1996), <https://doi.org/10.1029/95JD03410>, and C. MacFarling Meure and colleagues, Geophysical Research Letters 33, L14810 (2006), <https://doi.org/10.1029/2006GL026152>.

The book references are `scrippsco22026`, `etheridge1996` and `macfarlingmeure2006`.

## What it holds

- `extract/mauna-loa.csv`: each month from March 1958 to November 2026. `co2_ppm` is the measured mean of the month, in molecules of CO2 in a million molecules of dry air. `filled_ppm` is the same, and in a month without a value it is the smooth curve of the source. From December 2022 to February 2023 the instrument stood on the neighbour Maunakea (`MKO`), because the volcano had cut the road and the power.
- `extract/south-pole.csv`: each month from January 1957, from flasks that are filled there and measured in California.
- `extract/ice-and-air.csv`: 184 years from the year 13 to 2020. Up to 1958 the air was in bubbles of ice. From 1959 on it is the mean of Mauna Loa and the South Pole.

## Uncertainty

- The authors of the ice record give 1.2 ppm for the uncertainty of one value. The air in a bubble is a mean over some years, because the snow above it is open for a long time before it closes.
- The files of the months give no uncertainty. All values are on the scale of 2012 of the program, and the program may change them when a standard gas is measured again.
- A month with a filled value is no measurement. At Mauna Loa these are June and October 1958 and February to April 1964. At the South Pole the early years have many, because few flasks were filled: 70 months before 1970.
- The rows of `ice-and-air.csv` are in the order of the years. The source has a few of them in another order.

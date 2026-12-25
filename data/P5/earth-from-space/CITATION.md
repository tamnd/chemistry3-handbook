# Citation

X. Chen, X. Huang, Q. Yue, B. H. Kahn, T. Michaels, K. Mattingly, N. B. Miller, A. Merrelli and B. J. Drouin, the data record of the paper *Spectral Outgoing Longwave Radiation Derived From the Polar Radiant Energy in the Far Infrared Experiment (PREFIRE) Measurements: Algorithms and Validations*, Zenodo, record 17477038, <https://zenodo.org/records/17477038>. The book reference is `chen2026prefire`. The paper itself is in the *Journal of Geophysical Research: Atmospheres* 131, e2025JD045879 (2026), <https://doi.org/10.1029/2025jd045879>.

## What the numbers are

The heat light that leaves the Earth upward, in all directions together, for one square metre and for thirteen strips of the spectrum. The numbers belong to the instrument AIRS on the satellite Aqua, which passed over the same place at nearly the same time as a small PREFIRE satellite. The record has them for a comparison.

We chose three places with a clear sky: warm land in the north of Russia, cold land in Canada, and the high ice of Antarctica.

## Files

| File | What it holds |
| --- | --- |
| `extract/strips.csv` | The place, the number of the strip in the record, its two edges in micrometres, and the heat light in watts for each square metre. The strips over Antarctica have other edges, because they follow the second PREFIRE satellite |
| `extract/places.csv` | The latitude, the longitude, the time, the file of the record and the column in it, counted from 0 |

The two files with the ending `.nc` in `SHA256SUMS` are the ones of the record from which we took the numbers.

## What we changed

- We rounded the edges to 0.0001 µm and the heat light to 0.001 W/m². We took thirteen strips of 63 and three places of 264.
- The record gives the unit of the edges as "per centimetre". The numbers are micrometres: each strip is 0.84 µm wide, as the paper says.

## Uncertainty

Not all of it is measured.

- AIRS measures from 3.74 to 15.4 µm, with gaps (`nasaairs2026`). All light with longer waves comes from a calculation: the last strips of each place, and most of the strip around 15.6 µm. The makers of the record fill in what the instrument does not see with a calculation that learned from many spectra (`huang2008`, `chen2026prefire`).
- The instrument looks in one direction at a time. The step from there to the light in all directions is a calculation too.
- The measurement and the calculation have an uncertainty that the record does not give for one place. The mean difference between two satellites is given in the abstract of the paper for the whole heat light: 2.8 W/m², with a spread of 5.7 W/m².
- Four other places of the second file have numbers around 15 µm that jump from strip to strip. We did not use them.

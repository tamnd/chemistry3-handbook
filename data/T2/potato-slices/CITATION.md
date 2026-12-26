# Citation

I. Boutelba, S. Zid, P. Glouannec, A. Magueresse and S. Youcef-ali, "Experimental data on convective drying of potato samples with different thickness", *Data in Brief* **18**, 1567-1575 (2018). doi:[10.1016/j.dib.2018.04.065](https://doi.org/10.1016/j.dib.2018.04.065).

The book reference is `boutelba2018` in `refs/boutelba2018.yaml`.

## What was measured

Three slices of fresh potato, 5, 10 and 15 mm thick and about 30 by 40 mm, hung from a balance in a stream of air of 51 °C and 1 m/s with 8 percent relative humidity. The authors read the mass and the temperatures every 30 minutes until the mass stood still.

## Files

`fetch.py` reads both files from the text of the article, so nobody typed them.

`extract/slices.csv` is Table 1, one row for each slice, with its size and mass at the start and the state of the air.

| Column of `extract/readings.csv` | What it holds |
| --- | --- |
| `slice` | 1, 2 or 3, for 5, 10 and 15 mm |
| `time_min` | Time since the start |
| `air_C` | Temperature of the air |
| `centre_C` | Temperature in the middle of the slice |
| `surface_C` | Temperature of the surface, the mean of the left and the right side |
| `mass_g` | Mass of the slice |

## Uncertainty

- The balance reads to 0.01 g and the thermocouples to 0.01 °C, as the authors write. That is the step of the reading and not the scatter between two potatoes.
- There is one slice for each thickness. So a difference of some percent between two slices has no meaning.
- The slices shrink. Table 2 of the article has their sizes in time, and we do not use it.

## What we do not take over

The article also computes diffusion coefficients of the water from these readings. We did not check them, and the book does not use them.

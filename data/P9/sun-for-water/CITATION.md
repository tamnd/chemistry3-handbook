# Citation

The standard spectrum ASTM G173-03, the column for a tilted surface on the ground, as the file `ASTMG173.csv` of pvlib-python, commit 2d0ed71e, <https://github.com/pvlib/pvlib-python/blob/2d0ed71e1308293b3081979404f8e90f2f2dde1e/pvlib/data/ASTMG173.csv>. The book reference is `pvlibspectrum2026`.

## Files

`extract/bands.csv`: 92 bands of 10 nm, from 280 to 1200 nm. `power_W_m2` is the power of sunlight in the band on one square metre. `photons_mmol_m2_s` is the number of photons in the band, in millimoles for each square metre and second. Both are sums that `fetch.py` made with straight lines between the points of the spectrum.

## Uncertainty

The spectrum is a computed standard for a clear sky, with the Sun about 42 degrees over the horizon and a surface that is tilted by 37 degrees. It is not a measurement on a real day. Below 320 nm the light changes much with the height of the Sun and with the ozone. The whole spectrum has about 1000 W on a square metre, and the light beyond 1200 nm is not in this table.

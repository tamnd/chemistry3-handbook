# Citation

| Column | Source |
| --- | --- |
| `space_W_m2_nm`, `ground_W_m2_nm` | The standard spectrum ASTM G173-03 as the file `ASTMG173.csv` of pvlib-python, commit 2d0ed71e, <https://github.com/pvlib/pvlib-python/blob/2d0ed71e1308293b3081979404f8e90f2f2dde1e/pvlib/data/ASTMG173.csv> |
| `redness` | Computed by `fetch.py` from the three equations in the final rule of the U.S. Food and Drug Administration of 17 June 2011, Federal Register 76, 35620, <https://www.govinfo.gov/content/pkg/FR-2011-06-17/html/2011-14766.htm> |

## Files

| File | What it holds |
| --- | --- |
| `extract/light.csv` | From 280 to 420 nm in steps of 1 nm: the power of sunlight outside the air and on the ground, in watts on a square metre for each nanometre, and how strongly the wavelength reddens skin, with 1 for the strongest. The redness ends at 400 nm |

## Uncertainty

- The spectrum is a computed standard for a clear sky, with the sun about 42 degrees over the horizon and a surface that is tilted by 37 degrees. On a real day the light below 320 nm changes much with the height of the sun and with the ozone.
- Below 295 nm almost nothing arrives, and the numbers there have no meaning for skin.
- The curve of redness is an agreement about a mean skin. The skin of one person can differ in strength and in form.

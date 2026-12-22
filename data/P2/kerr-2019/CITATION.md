# Citation

R. Kerr, W. M. Thomson and D. J. Smith, "Mathematical modelling of the vitamin C clock reaction", *Royal Society Open Science* **6**, 181367 (2019). doi:[10.1098/rsos.181367](https://doi.org/10.1098/rsos.181367).

The book reference is `kerr2019` in `refs/kerr2019.yaml`.

## What was measured

Two clear liquids are mixed, and after a while the mixture turns dark blue at once. The authors made the vitamin C clock with things from a pharmacy and a kitchen, and took the time from the mixing to the blue, with ten recipes and two repeats each. Each mixture has 5 mL of a vitamin C solution, 2.5 to 10 mL of 3 % Lugol's iodine, 15 mL of 3 % hydrogen peroxide, starch and 120 mL of warm water.

## Files

`extract/switch-times.csv` is Table 1. `fetch.py` reads it from the text of the article, so nobody typed it.

| Column | What it holds |
| --- | --- |
| `part` | 1 for part (a) of the table, where the vitamin C changes; 2 for part (b), where the iodine changes |
| `water_mL`, `stock_mol_per_L` | The water for one tablet of 1000 mg of vitamin C, and the concentration of that solution |
| `lugol_mL` | The Lugol's iodine in the mixture |
| `c0_mol_per_L`, `m0_mol_per_L` | Vitamin C, and all the iodine atoms, in the mixture at the start |
| `t1_s`, `t2_s` | The two repeats |
| `mean_s`, `u_mean_s` | The mean and its standard error, half the difference of the repeats |

The mixture with 60 mL and 5 mL is in both parts. It is one pair of measurements, so count it once in a fit.

## Uncertainty

- The authors give no error for the times. With two repeats the standard error `u_mean_s` is a rough guide: it goes from 1.6 to 34 s, and for one mixture it can be far too small by chance.
- The liquids were stirred by hand for 5 s, and a person saw the change of colour.
- The water came warm from the tap, at 40 °C. The paper does not give the temperature during the runs, so the rate constant belongs to an unknown temperature between that of the room and 40 °C.
- The line t = c0/(k0 m0^2) through the origin, with one weight for each mixture, gives k0 = 0.57 L/(mol s). The paper has the same value.
- A caption of the paper has a concentration "0.033" of vitamin C where the table has 0.0033.

The authors also have a data set on Dryad, doi:10.5061/dryad.68q4hf7. This folder does not use it: Dryad did not give the files to a program without an account on 2026-12-22.

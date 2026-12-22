# Citation

National Institute of Standards and Technology, *NIST Chemistry WebBook*, Standard Reference Database 69, "Thermophysical Properties of Fluid Systems", water at a constant pressure of 1.01325 bar, <https://webbook.nist.gov/chemistry/fluid/>, read on 2026-12-23. The book reference is `nistfluid2026` in `refs/`.

These are not readings. The page computes them from an equation for the properties of water that was fitted to the measurements of many laboratories.

## Files

| File | What it holds |
| --- | --- |
| `extract/density-40.csv` | `t_C`: the temperature in °C, from 1 to 40 in steps of 1. `density_kg_m3`: the density in kg/m³, with the four decimals of the page |

The first ten rows are the same as those of `data/F1/nist-water`, which were read one day earlier.

## Uncertainty

- The page gives no error for a single number, and the last decimal is rounded.
- The numbers hold for pure water without air in it. Tap water holds salts and air.

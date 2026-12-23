# Citation

National Institute of Standards and Technology, *NIST Chemistry WebBook*, Standard Reference Database 69, "Thermophysical Properties of Fluid Systems", water, <https://webbook.nist.gov/chemistry/fluid/>, read on 2026-12-23. The book reference is `nistfluid2026` in `refs/`.

These are not readings. The page computes them from an equation for the properties of water that was fitted to the measurements of many laboratories.

## Files

`extract/water-1bar.csv`, `water-100bar.csv`, `water-200bar.csv`, `water-500bar.csv` and `water-1000bar.csv` hold liquid water from 1 to 61 °C in steps of 1. Each row has the volume of one mole in cm3 (the volume of the page in m3/kg, times 18.015268 g/mol), the entropy, and the two heat capacities, at constant volume and at constant pressure, in J/(mol K).

## Uncertainty

- The page gives no error for a single number.
- The entropy of the page and the volumes come from the same equation, so the relation of Maxwell between them holds by construction. `fetch.py` checks it. It is a test of the sums, and not of the relation.
- The zero of the entropy is the one of the page: liquid water at its triple point. Only differences have a meaning here.

# Citation

Made for Chemistry 3.0, Q2, Chapter 10, in December 2026, with PySCF 2.15.1 and its package pyscf-properties, <https://github.com/pyscf/properties>. RDKit 2026.9.3 gave the first shapes. *Nothing here is measured.*

*The folder holds one run of 18: formaldehyde with B3LYP/6-31G\*.* The others are still to come. Their runs had not ended on 28 December 2026. Two tables, `heavy.csv` and `shieldings.csv`, come with them. The waves of other molecules and other methods are in `data/Q2/waves-6-31gs`. Others computed them.

`fetch.py --make` makes all tables. For each molecule it walks downhill to the nearest lowest point. There it computes the waves, their strengths and their motions, or the shielding of each nucleus.

## Files

| File | What it holds |
| --- | --- |
| `extract/energies.csv` | method, set, number of functions, energy in hartree, dipole in debye |
| `extract/places.csv` | the places of the atoms at the lowest point, in pm |
| `extract/waves.csv` | computed waves in 1/cm, with no factor, and strengths in km/mol |
| `extract/motions.csv` | the motion of each atom in each wave, as a list of numbers with the length 1 |

## Uncertainty

- `fetch.py --check` counts the runs, the waves and the atoms, looks for imaginary waves, and names the runs that are still to come.
- The walk downhill uses fitted pairs of electrons, and the waves are computed with no such fit. So the point stands a little away from the true lowest point. The walk ends at a slope five times smaller than usual.
- Each number is that of a model: one molecule in empty space, with straight springs. The chapter compares the waves with measured bands, and the misfit is much larger than the error of the arithmetic.

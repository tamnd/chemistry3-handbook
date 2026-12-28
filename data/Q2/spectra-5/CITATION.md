# Citation

Made for Chemistry 3.0, Q2, Chapter 10, in December 2026, with PySCF 2.15.1 and its package pyscf-properties, <https://github.com/pyscf/properties>. RDKit 2026.9.3 gave the first shapes. *Nothing here is measured.*

`fetch.py --make` makes all tables again. For each molecule it walks downhill to the nearest lowest point. There it computes the waves, their strengths and their motions, or the shielding of each nucleus.

## Files

| File | What it holds |
| --- | --- |
| `extract/energies.csv` | method, set, number of functions, energy in hartree, dipole in debye |
| `extract/places.csv` | the places of the atoms at the lowest point, in pm |
| `extract/waves.csv` | computed waves in 1/cm, with no factor, and strengths in km/mol |
| `extract/motions.csv` | the motion of each atom in each wave, as a list of numbers with the length 1 |
| `extract/heavy.csv` | the waves of water with one and with two atoms of heavy hydrogen, from the same constants |
| `extract/shieldings.csv` | the shielding of each nucleus in ppm, for the molecule with no neighbours |

The shieldings of all sets are for the shape of B3LYP/6-31G*.

## Uncertainty

- `fetch.py --check` counts the runs, the waves and the atoms, and looks for imaginary waves.
- The walk downhill uses fitted pairs of electrons, and the waves are computed with no such fit. So the point stands a little away from the true lowest point. The walk ends at a slope five times smaller than usual.
- Each number is that of a model: one molecule in empty space, with straight springs. The chapter compares waves and shieldings with measured values, and the misfit is much larger than the error of the arithmetic.
- Formaldehyde with three methods, and acetone and tetramethylsilane with two methods and two sets, show how far the method and the set move the numbers.

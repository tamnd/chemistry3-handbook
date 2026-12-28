# Citation

Made for Chemistry 3.0, Q2, Chapter 11, in December 2026, with PySCF 2.15.1, <https://github.com/pyscf/pyscf>. *Nothing here is measured.*

*The folder holds three runs of 29, all for water:* the charges in the sets STO-3G and 6-31G\*, and the orbitals in STO-3G. The others are still to come. Their runs had not ended on 28 December 2026.

`fetch.py --make` makes all tables again. It walks downhill with B3LYP/6-31G* to the nearest lowest point of each molecule. At this shape it computes one cloud with B3LYP in each set, and cuts it by five rules. A run that is here already is not made again.

## Files

| File | What it holds |
| --- | --- |
| `extract/places.csv` | the places of the atoms at the lowest point, in pm |
| `extract/charges.csv` | the charge of each atom by five rules, in units of the elementary charge |
| `extract/dipoles.csv` | the dipole moment of the cloud in debye, with the number of functions and the energy in hartree |
| `extract/fit.csv` | the misfit of the charges from the field, and the misfit when one charge is moved by 0.1 |
| `extract/levels.csv` | *still to come:* the filled levels and the lowest empty one of ten molecules by Hartree-Fock and by B3LYP, in eV |
| `extract/absorption.csv` | *still to come:* the first excited states by the response of the B3LYP cloud, in eV, for water, ethene and formaldehyde |
| `extract/free-atoms.csv` | *still to come:* the density of the free atoms H, C, N and O against the distance |
| `extract/plane.csv` | *still to come:* the density of methanol in planes at several heights |
| `extract/bond.csv` | *still to come:* the density of methanol along the line through carbon and oxygen |
| `extract/walls.csv` | *still to come:* the potential on walls of the same density round water, methanol and formaldehyde |
| `extract/functions.csv` | the seven functions of water in STO-3G |
| `extract/orbitals.csv` | the filled orbitals of water by Hartree-Fock/STO-3G, before and after a turn |

The levels in `orbitals.csv` come from PySCF. The turn to two bonds and two lone pairs was made with a short program of our own, by the same rule of Boys as in `fetch.py`, from the tables `places.csv`, `functions.csv` and the levels.

The five rules are those of Mulliken, of Löwdin, the intrinsic one (with the small set MINAO of PySCF), the shares of free atoms after Hirshfeld, and the fit to the potential on four walls. The free atoms come from Hartree-Fock in the same set, with their electrons spread evenly over all directions.

## Uncertainty

- `fetch.py --check` counts the runs and the atoms, and it says how many runs are still to come. It tests that the charges of each molecule add up to zero, and that the two pictures of the orbitals of water belong to one cloud.
- The charges have no measured value, so the tables have no error for them. The chapter shows how far they move with the rule and with the set.
- The dipole moments belong to the shapes of B3LYP/6-31G*, and to one molecule in empty space that does not swing.
- The fit depends on the points. We took four walls at 1.4, 1.6, 1.8 and 2.0 times the size of the atoms, and no pull of the charges toward zero.

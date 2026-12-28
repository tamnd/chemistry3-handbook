# Citation

- **All steps, slopes, curvatures and lengths** were computed for Chemistry 3.0 on 28 December 2026 by the program `fetch.py` in this folder, with PySCF 2.15.1, <https://doi.org/10.1063/5.0337441>.
- **The walks** were done by geomeTRIC 1.1.1, <https://geometric.readthedocs.io/en/latest/how-it-works.html>, which asks PySCF for each energy and its slopes. The walks with the ending `-learned-from-nothing` were done by the BFGS method of SciPy 1.18.1 in plain x, y and z.
- **The first shapes** of ethanol and butane come from RDKit 2026.9.3 with a fixed start number.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/steps.csv` | The energy at each step of each walk: water from four starts and flat ammonia with cc-pVDZ, ethanol and butane with STO-3G, all by the method of Hartree and Fock |
| `extract/places.csv` | The places of all atoms and the slopes at each step |
| `extract/waves.csv`, `extract/motions.csv` | The waves of the last shape of a walk and the motion of the atoms in each wave. A number below zero stands for a negative curvature |
| `extract/bends.csv` | The curvatures of the last shape, one line for each pair of coordinates |
| `extract/one-bond.csv` | Water with one bond pulled from 80 to 130 pm, energy and slope along the bond |
| `extract/prices.csv` | The time of the processor for one energy and for all slopes of it |
| `extract/stiff-and-soft.csv` | The cost of a stretch, a bend and a twist of the hydrogen in the OH group of ethanol, for the same path in pm |
| `extract/lengths.csv` | The lengths of nine bonds at the lowest energy, by Hartree-Fock and by B3LYP, both with def2-TZVP |

## Uncertainty

- The energies are exact to about 0.000001 hartree for the method and the set that are named. They are no measured numbers.
- The end of a walk is as good as its rule to stop. The marks of geomeTRIC leave a length open by a few hundredths of a pm, and a soft twist by some tenths of a degree.
- The times are from two threads of a server that did other work too. Each time is the least of three. They show the order of size and no more.
- The lengths are those of the lowest place of the curve. A measured length that is a mean over the shaking of the atoms is not the same thing.

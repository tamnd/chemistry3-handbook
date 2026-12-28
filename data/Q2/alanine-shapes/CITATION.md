# Citation

- **The energies of a study** (`extract/study.csv`) are from V. Barone, M. Fusè, F. Lazzari and G. Mancini, Journal of Chemical Theory and Computation 19 (2023), 1243, <https://doi.org/10.1021/acs.jctc.2c01143>, in cm⁻¹ above shape I.
- **All other numbers** were computed for Chemistry 3.0 on 28 December 2026 by the program `fetch.py` in this folder: MMFF94 with RDKit 2026.09.3, GFN2-xTB with xtb 6.7.1, and B3LYP-D4 and MP2 with PySCF 2.15.1.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/starts.csv` | 36 starts by rule and 100 by chance: three angles in degrees, the valley in which the start ended, and its energy by MMFF94 |
| `extract/cheap.csv` | The eleven valleys of MMFF94, and the same shapes after GFN2-xTB: energy and Gibbs energy at 298.15 K |
| `extract/turn.csv` | The energy by GFN2-xTB while the bond to the acid group is turned in steps of 15 degrees, in both directions, for two places of the last hydrogen |
| `extract/shapes.csv` | The places of the atoms at each level |
| `extract/energies.csv` | B3LYP-D4 and MP2 at the shapes of B3LYP-D4/def2-SVP, in hartree, and the dipole moment |
| `extract/study.csv` | The thirteen shapes of the study: two electronic energies, the energy with the smallest motion, and two Gibbs energies |

## Uncertainty

- The numbers of a method are exact to the digits that are printed, for this method and this set of functions. They are no measured numbers.
- The methods disagree by far more than the last digit: shape 4 lies 17.3 kJ/mol above the lowest shape with MMFF94, and is the lowest one with GFN2-xTB.
- Eleven valleys were found by two lists of starts. Nobody can say that there is no other valley of MMFF94.
- Two pairs of valleys of MMFF94 (4 and 6, 10 and 11) become one shape each with GFN2-xTB.
- The Gibbs energies treat each motion as a spring. For a molecule with three bonds that turn this can be wrong by some kJ/mol.
- The rotational constants of the study for the two measured shapes lie within 1.2 percent of the measured ones. We found no number for the error of its energies.

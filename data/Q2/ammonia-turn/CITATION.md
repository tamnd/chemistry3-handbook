# Citation

- **All tables** were computed for Chemistry 3.0, Q2, Chapter 5, on 28 and 29 December 2026 by the program `fetch.py` in this folder, with PySCF 2.15.1, <https://doi.org/10.1063/5.0337441>, geomeTRIC for the searches and the D4 correction of the package dftd4.
- **The best value for the height of the pass**, 1767 ± 12 cm⁻¹ for nuclei at rest, is not in these tables. It is from `klopper2001`, <https://doi.org/10.1002/jcc.1088>, and only its abstract was read.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/barrier.csv` | Bent and flat ammonia in their best shapes, by five methods in seven sets: bond, angle H-N-H, height of nitrogen over the plane, two energies and the difference |
| `extract/curve.csv` | The energy at eight heights of the nitrogen atom, each with the best bond length there, by B3LYP-D4/def2-TZVP |
| `extract/waves.csv` | All waves of bent and flat ammonia (B3LYP-D4/def2-TZVP), of staggered and eclipsed ethane and of propane with both ends eclipsed (B3LYP-D4/def2-SVP). A wave with a minus is an imaginary one. The names with `-heavy` have deuterium in place of hydrogen |
| `extract/arrows.csv` | How the atoms move in each wave. The longest arrow has the length 1 |
| `extract/starts.csv` | Two searches for the bent shape, one from a flat start and one from 3 pm over the plane |
| `extract/ethane-turn.csv` | Ethane with one end turned by 0 to 60°, all else kept, by B3LYP-D4/def2-TZVP |
| `extract/*.xyz` | The five shapes, in ångström |

Energies are in hartree, slopes in hartree per bohr and waves in 1/cm.

## Uncertainty

- *Nothing here is measured.* The numbers show what a method gives, with its error. The nuclei are at rest, and no zero-point energy is in the energies.
- MP2 and CCSD(T) keep the two inner electrons of nitrogen out of the calculation. They stop at cc-pVTZ, and CCSD(T) was not run in the four oldest sets. This saves hours.
- The lowest place was found with parabolas through computed points or with the search of Nelder and Mead. The bond lengths are good to about 0.05 pm, and the energies depend on them only in the last digit.
- The waves are for small swings on a parabola. Real swings of N-H bonds are some percent lower.
- In a set without d functions the bent shape can be hardly lower than the flat one. Its height and angle are then uncertain, since the ground is nearly level.

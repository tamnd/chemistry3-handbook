# Citation

- **All tables** were computed for Chemistry 3.0, Q2, Chapter 5, on 28 and 29 December 2026 by the program `fetch.py` in this folder, with PySCF 2.15.1, <https://doi.org/10.1063/5.0337441>, geomeTRIC for the searches and the D4 correction of the package dftd4. The four starting shapes come from the force field MMFF94 in RDKit.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/shapes.csv` | Chair, half-chair, twist and boat of cyclohexane: has the search settled, the energy by B3LYP-D4/def2-SVP, and the energy of the same shape by B3LYP-D4/def2-TZVP |
| `extract/waves.csv` | The 48 waves of each shape by B3LYP-D4/def2-SVP. A wave with a minus is an imaginary one |
| `extract/arrows.csv` | How the atoms move in the first three waves of each shape. The longest arrow has the length 1 |
| `extract/way.csv` | The steepest way down from the half-chair to both sides: way gone, energy, and the places of the six carbon atoms |
| `extract/way-end-one.xyz`, `extract/way-end-two.xyz` | The last places of the two ways |
| `extract/*.xyz` | The four shapes, in ångström. The first six atoms are the carbon atoms, in the order of the ring |

Energies are in hartree, waves in 1/cm, and the way is in Å·u^½.

## Uncertainty

- *Nothing here is measured.* The nuclei are at rest, and no zero-point energy is in the energies.
- The pushes between electrons were computed with a helping set (density fitting). This changes the differences of energies by less than the method does.
- The way was followed in steps of 0.5 Å·u^½ with curvatures that are mended from step to step, and it stops after 18 steps on each side, before the bottom is reached.
- The boat and the twist differ by little energy, and the ground between them is soft. So the lowest waves of these two shapes are less certain than all others.

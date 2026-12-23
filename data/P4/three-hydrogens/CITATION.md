# Citation

Calculated for Chemistry 3.0 with PySCF 2.15.1. The program is described in Qiming Sun and others, "PySCF: the Python-based simulations of chemistry framework", *WIREs Computational Molecular Science* **8**, e1340 (2018). doi:[10.1002/wcms.1340](https://doi.org/10.1002/wcms.1340). Address of the program: <https://pyscf.org>.

PySCF makes the integrals and the orbitals. The lowest state of the three electrons is found by the program `fetch.py` itself.

## What the numbers are

The energy of three hydrogen atoms with their nuclei fixed at given places, in kJ/mol above one H atom and one H₂ molecule far apart, with H₂ at its lowest point. The motion of the nuclei at the lowest level is not in the numbers. Method: full configuration interaction, which is the exact answer inside a set of basis functions. Basis: cc-pVTZ (42 functions) for the map and cc-pVQZ (90 functions) near the pass.

## Files

The source is a calculation, so `SHA256SUMS` has the checksum of the program package that made it, as the Python Package Index gives it.

`extract/map.csv` has three atoms on one straight line. It lists 946 points, with each distance from 50 pm to 260 pm in steps of 5 pm. The point with the two distances in the other order has the same energy and is not listed.

| Column | What it holds |
| --- | --- |
| `a_pm` | The distance from the first atom to the middle one |
| `b_pm` | The distance from the middle atom to the last one, never smaller than `a_pm` |
| `energy_kJ_per_mol` | The energy |

`extract/near-the-pass.csv` has 24 points for the lowest point of H₂ and for the pass.

| Column | What it holds |
| --- | --- |
| `what` | `H2`: one molecule and an atom far away. `both`: two equal distances. `one-longer`: one distance larger and the other smaller by the same length. `bent`: the last atom is turned out of the line |
| `a_pm`, `b_pm` | The two distances |
| `bend_deg` | The angle by which the last atom is turned out of the line |
| `energy_kJ_per_mol` | The energy |

## Uncertainty

- The set of basis functions sets the limit. The pass is at 40.6 kJ/mol with cc-pVQZ and about 1 kJ/mol higher with cc-pVTZ. The best published value for the pass is 40.2 kJ/mol.
- The nuclei are fixed, and the energy is the one of the lowest state of the electrons. Both are assumptions of the map.

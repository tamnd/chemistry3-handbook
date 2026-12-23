# Citation

Calculated for Chemistry 3.0 with PySCF 2.15.1. The program is described in Qiming Sun and others, "PySCF: the Python-based simulations of chemistry framework", *WIREs Computational Molecular Science* **8**, e1340 (2018). doi:[10.1002/wcms.1340](https://doi.org/10.1002/wcms.1340). Address of the program: <https://pyscf.org>.

The places of the nuclei are measured ones. H₂ is from the NIST Chemistry WebBook (`linstrom2026`). The others are from the Computational Chemistry Comparison and Benchmark Database (`cccbdb2022`), as in the folder `structures/` of this repository.

## What the numbers are

The electric potential on the surface of nine single molecules: H₂, HCl, CO₂, H₂O, NH₃, CCl₄, SO₂, BF₃ and CH₃Cl. The surface is where the cloud of the electrons has fallen to 0.002 electrons in a cubic bohr. The view is from the front, and only the side that looks to the eye is in the table. Method: density functional B3LYP. Basis: aug-cc-pVTZ. A place with more volts pushes a small plus charge away more strongly.

## Files

The source is a calculation, so `SHA256SUMS` has the checksum of the program package that made it, as the Python Package Index gives it.

`extract/NAME-map.csv` for each molecule, for example `extract/h2o-map.csv`:

| Column | What it holds |
| --- | --- |
| `u_pm` | The place to the right, in steps of 8 pm |
| `v_pm` | The place upward, in steps of 8 pm |
| `w_pm` | The place of the surface toward the eye |
| `potential_V` | The potential at this place of the surface, in volts |

`extract/nuclei.csv` has the places of the nuclei in the same axes. `extract/totals.csv` has for each molecule the number of electrons, the dipole moment with the two density functionals B3LYP and PBE, and the lowest and the highest potential in the view.

## Uncertainty

- `fetch.py --check` compares the computed dipole moments with the measured ones in `data/P1/dipoles-1967`. The two agree within 0.12 D for each molecule.
- The table has steps of 8 pm. The edge of a molecule is steep there, so its last point can miss the true edge by up to 8 pm, and the highest and the lowest value by some tenths of a volt.
- The potential itself was not compared with a measurement. The value for the surface, 0.002, is a choice. With another choice the maps have other numbers.

# Citation

Calculated for this book on 2026-12-24 with PySCF 2.15.1: Q. Sun and others, *Recent developments in the PySCF program package*, The Journal of Chemical Physics **153**, 024109 (2020), doi:[10.1063/5.0006074](https://doi.org/10.1063/5.0006074). The authors now ask for a newer paper, the book reference `sun2026`. The program is at <https://github.com/pyscf/pyscf>, and the file that we used is the package `pyscf` 2.15.1 of <https://pypi.org/project/pyscf/2.15.1/>. Nobody else has published these numbers. The program `fetch.py` of this folder makes them again.

The places of the atoms and the measured dipole moment of propenal are from the NIST Computational Chemistry Comparison and Benchmark Database, SRD 101, release 22, page <https://cccbdb.nist.gov/exp2x.asp?casno=107028&charge=0>, the book reference `cccbdbpropenal2022`. We read the tables and not the papers behind them.

## What the numbers are

One charge for each atom of propenal, in the long shape (trans) in which C=C and C=O point to opposite sides. The method is that of `data/O1/charges-o1`: density functional theory, B3LYP with the functions def2-TZVPD, then the electrostatic potential at some thousand points round the molecule, and then the point charges at the nuclei that give this potential as well as they can. So the map of propenal can stand beside the map of propene from that folder, with one scale for both.

The potential on the skin is the quantity that the maps show. A single charge is only a means to it. It is one of many ways to divide the electrons, and it may even have the other sign than a chemist expects. Do not print a single charge of this table as "the charge of the atom".

## Files

| File | What it holds |
| --- | --- |
| `extract/places.csv` | The places of the atoms that the calculation takes as given, in angstroms: the measured ones, as in `structures/propenal.yaml` |
| `extract/charges.csv` | For each atom its number, the symbol, the place in angstroms and the charge in units of the elementary charge |
| `extract/molecules.csv` | The charge of the molecule, where the places come from, the number of points, the misfit and the dipole moment of the calculation |

## Uncertainty

- The misfit is the mean difference between the potential of the point charges and the potential of the calculation, as a part of the potential itself. For propenal it is 0.10.
- The dipole moment of the calculation is 3.46 debye, and that of the point charges is 3.48 debye. The measured one is 3.12 debye. The three do not come from one another.
- Point charges at the nuclei cannot show what is not round at one atom, as the lone pairs of oxygen one by one. Do not draw these places from this table.
- The calculation is for a single molecule in the empty space and in one shape. In water the charges are larger, and the other shape (cis) has another potential.
- Another method or another choice of points changes a charge by some hundredths, and for a carbon atom inside the molecule by more.

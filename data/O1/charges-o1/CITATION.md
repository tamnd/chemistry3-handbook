# Citation

Calculated for this book on 2026-12-23 with PySCF 2.15.1: Q. Sun and others, *Recent developments in the PySCF program package*, The Journal of Chemical Physics **153**, 024109 (2020), doi:[10.1063/5.0006074](https://doi.org/10.1063/5.0006074). The authors now ask for a newer paper, the book reference `sun2026`. The program is at <https://github.com/pyscf/pyscf>, and the file that we used is the package `pyscf` 2.15.1 of <https://pypi.org/project/pyscf/2.15.1/>. Nobody else has published these numbers. The program `fetch.py` of this folder makes them again.

## What the numbers are

One charge for each atom of 22 small molecules and ions, for the charge maps of the volume O1. The program calculates the electrons with density functional theory, B3LYP with the functions def2-TZVPD. Then it calculates the electrostatic potential at some thousand points round the molecule, at 1.2 to 2.0 times the van der Waals radius of the atoms. The charges are the point charges at the nuclei that give this potential as well as they can (least squares, with the right sum).

The potential on the skin is the quantity that the maps show. A single charge is only a means to it. It is one of many ways to divide the electrons, and it may even have the other sign than a chemist expects: the carbon atom of chloromethane gets a minus, and the three hydrogen atoms beside it get more than this in plus, so the skin of that end is poor. Do not print a single charge of this table as "the charge of the atom".

## Files

| File | What it holds |
| --- | --- |
| `extract/places.csv` | The places of the atoms that the calculation takes as given: the solid records of `structures/` |
| `extract/charges.csv` | For each atom its number, the symbol, the place in angstroms and the charge in units of the elementary charge |
| `extract/molecules.csv` | For each molecule its charge, where the places come from, the number of points, the misfit and the dipole moment of the calculation |

The word `calculated` in `molecules.csv` says that the places have the least energy with B3LYP and the smaller set of functions def2-SVPD. The atoms have the order of the record in `structures/`, with the hydrogen atoms after the others.

## Uncertainty

- The misfit is the mean difference between the potential of the point charges and the potential of the calculation, as a part of the potential itself. It is about 0.02 to 0.04 for the ions, 0.1 to 0.35 for polar molecules, and up to 0.71 where there is hardly any potential, as round methane and borane.
- Point charges at the nuclei cannot show what is not round at one atom: the empty orbital of borane, the small poor cap at the far end of bromine and iodine, and the lone pairs one by one. For hydrogen bromide the misfit is 0.55. Do not draw these places from this table.
- The dipole moment of the calculation is within 0.10 debye of the measured one for the eight molecules that are in `data/P1/dipoles-1967`. The dipole moment of the point charges differs from the calculated one by up to 0.29 debye.
- Most given places come from a force field, and some hydrogen atoms are a little nearer to or farther from their neighbour than in the real molecule.
- The calculation is for a single molecule in the empty space. In water the charges are larger.
- Another method or another choice of points changes a charge by some hundredths, and for a carbon atom inside a molecule by more.

# Citation

Calculated for this book on 2026-12-25 with PySCF 2.15.1: Q. Sun and others, *Recent developments in the PySCF program package*, The Journal of Chemical Physics **153**, 024109 (2020), doi:[10.1063/5.0006074](https://doi.org/10.1063/5.0006074). The authors now ask for a newer paper, the book reference `sun2026`. The program is at <https://github.com/pyscf/pyscf>, and `SHA256SUMS` has the checksum of the package `pyscf` 2.15.1 of <https://pypi.org/project/pyscf/2.15.1/>.

The measured shape of ethane for the table of overlaps, C-C 1.536 angstroms, C-H 1.091 angstroms and the angle H-C-C 110.9 degrees, is from the page of experimental shapes of NIST, the book reference `nistgeometry2022`.

## What the numbers are

Ethane, one molecule at rest in the empty space, while one end turns against the other. A turn of 60 degrees is the form with the hydrogen atoms in the gaps, and at 0 degrees they hide one another. Two methods, Hartree-Fock (HF) and B3LYP, both with the functions def2-TZVP.

## Files

| File | What it holds |
| --- | --- |
| `extract/turn.csv` | Seven turns for each method: the best shape for each turn, its energy in hartrees and the energy above the lowest form in kJ/mol. The last column is the largest slope that was left when the search stopped, in thousandths of a hartree for each angstrom, or for each 30 degrees |
| `extract/corners.csv` | Two turns for each method, each with the best shape of both turns: the energy and its four parts in hartrees (1 hartree is 2625.4996 kJ/mol) |
| `extract/overlap.csv` | The overlap of one full C-H bond with an empty partner, and with a full bond, at the other end, for the angles from 0 to 180 degrees. The orbitals are a model with the functions STO-3G, and no energy is computed from them |

## Uncertainty

- The two methods give 12.7 and 11.2 kJ/mol for the hill, and about 12.3 is measured (`data/O3/turn-barriers`). The motion of the atoms at zero temperature is not in the numbers.
- The four parts are hundreds of kJ/mol large when the shape may change, and a small change of the shape moves them by much. Other methods give other parts. The book uses them to show this.
- The lengths of the bonds are those of the method. The C-H bond of HF is about 0.6 pm shorter than the one of B3LYP. The book uses the changes with the turn, and not the lengths themselves.
- The overlaps belong to a model of the orbitals. Another choice of the mixes moves the place where the overlap goes through zero.

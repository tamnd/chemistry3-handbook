# Citation

Calculated for Chemistry 3.0. The three tables of the simple functions need Python only. The two tables of the many mixtures were made with PySCF 2.15.0, <https://pyscf.org>, and the set of functions cc-pVQZ that comes with it. The exact curve in the last column is that of Krzysztof Pachucki, *Physical Review A* **82**, 032509 (2010), doi:[10.1103/PhysRevA.82.032509](https://doi.org/10.1103/PhysRevA.82.032509) (`pachucki2010`), as `data/P1/pachucki-2010` has it. The constants are those of CODATA 2022 (`codata2022`).

## What the numbers are

Two electrons and two protons that stand still. One 1s function sits at each proton, with the exponent zeta: 1 for an unchanged hydrogen atom, or the value with the lowest energy at each distance. From these two functions come five functions of two electrons: both electrons in the sum, one electron at each atom, each of them with the best size, and the best mixture. Energies are in hartree with the push of the two protons in them, and lengths in bohr. Two hydrogen atoms far apart have -1 hartree.

## Files

The source is a calculation, so `SHA256SUMS` has the checksum of the program package PySCF, as the Python Package Index gives it.

| File | What it holds |
| --- | --- |
| `extract/curves.csv` | 15 distances. `S`: overlap. `E_orbitals`: both electrons in the sum. `E_atoms`: one at each atom, with the change of places; `E_atoms_fixed`: without it. `E_equal_spins`: one at each atom, equal spins. `E_second`: both in the difference, and `coupling`: the energy between it and the first. `E_mixed`: the best mixture, with the number in front of the ionic part over that of the covalent part, and the number of the second function over that of the first. All these with zeta 1. The names with `_size` are for the best size. `E_exact`: Pachucki |
| `extract/lowest.csv` | The lowest place of seven curves |
| `extract/halves.csv` | The chance that both electrons are in one half of the molecule |
| `extract/all-mixings.csv` | Ten distances, with a large set of functions: the best single product (`E_one_product`, the method of Chapter 13), two products with their best shapes, all pairs, all pairs of equal spins, and the chance that both electrons are in one half |
| `extract/kinds.csv` | At 1.4 bohr, the depth when the pairs may use only some of the functions |

## Uncertainty

- The formulas of the simple functions are exact, and the tables have eight decimals. The best size is found to about six figures.
- The large set of functions is finite. Its lowest curve lies 0.7 to 1.0 thousandths of a hartree above the exact one from 1 to 3 bohr, that is 0.02 to 0.03 eV.
- The chances of the large set come from sums over a grid and are good to 1 in the last figure.
- The nuclei stand still. A real molecule trembles, so what parts it is 0.27 eV less than the depth.

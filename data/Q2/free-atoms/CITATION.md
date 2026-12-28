# Citation

- **The energies** are from the Computational Chemistry Comparison and Benchmark Database (CCCBDB), NIST Standard Reference Database 101, Release 22, May 2022, editor Russell D. Johnson III, <https://cccbdb.nist.gov/>. We asked the page "energy" for one atom at a time on 28 December 2026 and took the ground state.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/energies.csv` | Total energies of single atoms of H, C, N and O at nine levels, in hartree |

The nine levels are those of the folder `many-levels`. The two folders together give the energy that takes a molecule apart into its atoms.

## Uncertainty

- The energies are printed with six decimals in hartree, 0.0026 kJ/mol each. They are computed numbers and no measured ones.
- An atom of hydrogen has one electron, so MP2 and CCSD(T) add nothing to HF. For these two methods we wrote the number of HF in the same set.
- An atom has no structure, so nothing of these numbers comes from a structure. In a difference with `many-levels`, each molecule stands at the structure of its own level.
- The energy of an atom has no small splitting by the spin of its electrons in it. For carbon and oxygen this is less than 1 kJ/mol.
- The program checks that each number lies close to the known energy of the atom, and that a larger set gives a lower energy.

# Citation

- **All energies, dipole moments and integrals** were computed for Chemistry 3.0 on 28 December 2026 by the program `fetch.py` in this folder, with PySCF 2.15.1, <https://doi.org/10.1063/5.0337441>.
- **The shape for the integrals** is that of Project 3 of the Programming Projects of the Crawford Group, <https://github.com/CrawfordGroup/ProgrammingProjects>. Its output page gives the energy −74.942079928192 hartree. Our last round gives −74.9420799282.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/ladder.csv` | One water molecule, O-H 95.78 pm and 104.48 degrees, by the method of Hartree and Fock in sixteen sets: number of functions, total energy, dipole moment, time |
| `extract/functions.csv` | The seven functions of the set STO-3G |
| `extract/one-electron.csv` | Overlap, motion and pull of the nuclei for each pair of the seven functions |
| `extract/two-electron.csv` | The 406 different pushes of the seven functions |
| `extract/rounds.csv` | The energy after each round, from the electrons of the bare nuclei, without a trick that makes the rounds fewer |
| `extract/levels.csv` | The seven levels at the end |

## Uncertainty

- The energies are exact to the digits that are printed, for this method and this set. They are no measured numbers. The method leaves out how two electrons keep apart, and this costs far more than the last step of the ladder.
- The measured dipole moment of water is 1.855 D. The numbers of the ladder come to rest near 2.0 D.
- The times are from two threads of a server that did other work too. They show the order of size and no more.

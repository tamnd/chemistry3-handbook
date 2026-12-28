# Citation

- **All tables but one** were computed for Chemistry 3.0 on 28 December 2026 by the program `fetch.py` in this folder, with PySCF 2.15.1, <https://doi.org/10.1063/5.0337441>.
- **`extract/exponents.csv`** is a copy of the exponents and the weights of nine sets for hydrogen and oxygen, from the library of sets inside PySCF 2.15.1. The papers of the sets are Hehre, Stewart and Pople 1969, Hehre, Ditchfield and Pople 1972, Dunning 1989, Kendall, Dunning and Harrison 1992, and Weigend and Ahlrichs 2005.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/exponents.csv` | Exponent and weight of each bell of nine sets, for hydrogen and oxygen |
| `extract/shapes.csv` | Water by the method of Hartree and Fock in nine sets: O-H length, angle, dipole moment and the three harmonic waves, each at the valley of its own set |
| `extract/ammonia.csv` | Ammonia by the same method in six sets: N-H length and H-N-H angle at the valley |
| `extract/chloride.csv` | Energies of the chloride ion and the chlorine atom in six sets, and their difference |
| `extract/chloride-cloud.csv` | Electrons of the chloride ion for each atomic unit of distance from the nucleus, along one direction, from 5 to 600 pm |
| `extract/pulled.csv` | Polarizability of water along its axis in nine sets, from the dipole moments in two weak fields of 0.002 atomic units |
| `extract/clouds.csv` | The cloud of water in the plane of the molecule in 6-31G and 6-31G**, and the change of the cloud in a field of 0.02 atomic units in 6-31G and aug-cc-pVTZ |
| `extract/rungs.csv` | Energy of water by Hartree and Fock, and the part that MP2 adds, on four rungs of the ladder cc-pVXZ. The inner pair of oxygen is not lifted |

Water has O-H 95.78 pm and 104.48 degrees in all tables but `shapes.csv`.

## Uncertainty

- The numbers are exact to about the digits that are printed, for this method and this set. They are no measured numbers. The method of Hartree and Fock leaves out how two electrons keep apart.
- The search for a valley stops when the length changes by less than 0.002 pm and the angle by less than 0.002 degrees. The waves are harmonic, and a measured wave is some percent lower.
- The energies in `rungs.csv` use fitted integrals. They differ from the direct ones in `water-ladder` by less than 0.0002 hartree.
- The chlorine atom is computed without the splitting by spin and orbit, which is a few kJ/mol.

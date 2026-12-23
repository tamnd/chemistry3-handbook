# Citation

Two sources are in this folder.

- **Computed.** All energies from one determinant, or from all arrangements, were computed for Chemistry 3.0 with PySCF 2.15.1 by the program `fetch.py` in this folder.
- **Measured.** The ionization energies are from A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, *NIST Atomic Spectra Database*, <https://physics.nist.gov/asd>, read on 2026-12-23. The table was saved as the text `HNe.txt`. It stays outside this folder, and `SHA256SUMS` has its checksum. The book reference is `kramida2024` in `refs/kramida2024.yaml`.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/ionization.csv` | All ionization energies of the atoms from hydrogen to neon, in eV, as the database gives them |
| `extract/atoms.csv` | For the same atoms: the energy of one determinant with the set cc-pV5Z (the orbitals of the two directions of spin may differ), the measured energy, the highest level with an electron, the energy of the ion computed again minus the energy of the atom, and the measured first ionization energy |
| `extract/terms.csv` | The parts of the energy of helium, lithium and beryllium: `h` for one electron, `J` and `K` for two, and the levels. For lithium both directions of spin have the same 1s orbital here, and `E_two_sets` is the energy when they may differ |
| `extract/argon.csv` | The radial distribution $4\pi r^2\varrho$ of the 18 electrons of argon, set cc-pVQZ |
| `extract/sets.csv` | $\ce{H2}$ and $\ce{HeH+}$ with five sets of functions, with one determinant and with all arrangements of the two electrons |
| `extract/water.csv` | The five levels of water with an electron, at a bond length of 95.78 pm and an angle of 104.48° |
| `extract/lengths.csv` | The form of lowest energy with one determinant and the set cc-pVTZ |
| `extract/relativity.csv` | Helium, beryllium and neon with one determinant, without relativity and with the X2C method, set cc-pV5Z uncontracted |

The measured energy of an atom is minus the sum of all its ionization energies. One hartree is 27.211386 eV.

## Uncertainty

- The calculations take the nucleus as a point at rest and leave out relativity. Our X2C calculation gives 0.138 hartree (3.7 eV) of relativity for neon. This is a part of the difference between the computed and the measured energy, and the chapter says so.
- With the set cc-pV5Z the energy of neon is about 0.0003 hartree above the limit of the method.
- The ionization energies are far more exact than any number that the chapter prints.

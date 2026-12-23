# Citation

Heats of atoms, crystals and dissolved ions: *Selected Values of Chemical Thermodynamic Properties*, National Bureau of Standards Technical Note 270, Washington, D.C.:

- Part 3, D. D. Wagman, W. H. Evans, V. B. Parker, I. Halow, S. M. Bailey and R. H. Schumm, January 1968. doi:[10.6028/NBS.TN.270-3](https://doi.org/10.6028/NBS.TN.270-3)
- Part 4, the same authors, May 1969. doi:[10.6028/NBS.TN.270-4](https://doi.org/10.6028/NBS.TN.270-4)
- Part 6, V. B. Parker, D. D. Wagman and W. H. Evans, November 1971. doi:[10.6028/NBS.TN.270-6](https://doi.org/10.6028/NBS.TN.270-6)
- Part 8, D. D. Wagman, W. H. Evans, V. B. Parker, R. H. Schumm and R. L. Nuttall, May 1981. doi:[10.6028/NBS.TN.270-8](https://doi.org/10.6028/NBS.TN.270-8)

Cells of the crystals: H. E. Swanson and others, *Standard X-ray Diffraction Powder Patterns*, National Bureau of Standards Circular 539, volumes 1, 2, 3, 4 and 7, Washington, D.C., 1953 to 1957.

Ionization energies: A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, *NIST Atomic Spectra Database*. Electron affinities: *NIST Chemistry WebBook*, NIST Standard Reference Database Number 69. Both were read in December 2026.

The book references are `wagman1968`, `swanson1953a`, `swanson1953`, `swanson1954`, `swanson1955`, `swanson1957`, `kramida2024` and `linstrom2026` in `refs/`.

## What it is

The numbers behind Chapter 2 of volume I1. From them `fetch.py` builds the ladder of 28 salts and finds the lattice enthalpy of each one. It finds the estimate of Born and Landé for 26 crystals too, and the heat of twelve formulas that borrow the lattice of a neighbour.

## Files

| File | What it holds |
| --- | --- |
| `extract/heats.csv` | The part, the printed page and the enthalpy of formation at 25 °C of 17 atoms, 28 crystals, HCl gas and 8 ions in water, in kcal/mol as printed |
| `extract/electrons.csv` | Up to three ionization energies of 15 elements and the electron affinities of 6, in eV |
| `extract/cells.csv` | The volume, the printed page, the pattern and the edge of the cubic cell of 26 crystals, in ångström as printed |

## How an ion in the gas is made

The enthalpy of formation of Na+ in the gas is the enthalpy of the atom, plus the ionization energy, plus 5/2 RT. The last part is 6.197 kJ/mol. It is there because the source counts the free electron as a gas at 25 °C. For Cl- the electron affinity and 5/2 RT go off the enthalpy of the atom. In a salt the two parts of 5/2 RT cancel.

The Technical Note prints its own values for these ions, and this folder does not use them. In part 3 the ions of the halogens come from older electron affinities: the chloride ion has -58.8 kcal/mol, which is 13 kJ/mol lower than the value of today. In part 8 the ion of lithium in the gas does not have the 5/2 RT in it. The Bureau repaired both in its edition of 1982.

## The edition of 1982

The chapter cites single values from that edition: D. D. Wagman and others, *The NBS Tables of Chemical Thermodynamic Properties*, Journal of Physical and Chemical Reference Data, volume 11, supplement 2. Its tables have a copyright notice, so no table of it is here. `fetch.py --check` compares the 28 ions that the chapter needs with the ones that it builds. They agree within 0.6 kJ/mol, with six exceptions: the three ions of aluminium (0.8), Ne+ (0.8), Na2+ (1.0) and the iodide ion (2.5). The edition of 1982 prints Ne+ and the iodide ion without a decimal.

## Uncertainty

- The source says that in general the uncertainty of a value is between 2 and 20 units of its last figure. For NaCl, -98.268 kcal/mol, that is at most 0.02 kcal/mol, or 0.08 kJ/mol. For CaF2, -291.5 kcal/mol, it is at most 8 kJ/mol.
- The ionization energies are known much better than the chapter needs. The electron affinities of the four halogens are good to 0.01 kJ/mol.
- The cells hold at 25 or 26 °C, with an error of 1 in the last or the last but one figure.
- An estimated heat of a formula that does not exist has the error of the loan. The chapter shows a band of 10 % of the lattice enthalpy.

## Who has read the numbers

- One reader took the heats from the text layer of the scans. The pages of the atoms and of many crystals were then read on the image, but not all of them. For 19 of the 54 species the folder `data/P2/nbs-270` has the same number from two other typings.
- All crystals, atoms and dissolved ions were then compared with the edition of 1982 after a change to kJ. They agree within the rounding.
- The cells were taken from the text layer of the scans, and there is no second typing of them. The check on them is weaker: for the salts of Li, Na, K and Rb the estimate must lie between 93 % and 97.5 % of the ladder.
- The reader was a program. No person has compared the tables with the pages yet.

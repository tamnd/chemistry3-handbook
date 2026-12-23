# Citation

Six atoms: A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, *NIST Atomic Spectra Database*, version 5.12, National Institute of Standards and Technology, Gaithersburg, Maryland, 2024. doi:[10.18434/T4W30F](https://doi.org/10.18434/T4W30F)

The oxygen molecule: P. J. Linstrom and W. G. Mallard, editors, *NIST Chemistry WebBook*, NIST Standard Reference Database Number 69, <https://webbook.nist.gov/chemistry/>.

Both were read on 2026-12-23. The book references are `kramida2024` and `linstrom2026` in `refs/`.

## What it is

Seven first ionization energies: helium, neon, argon, krypton, xenon and radon, and the oxygen molecule. They are the numbers behind Chapter 12 of volume I1. In its paper lab the reader makes the choice that Neil Bartlett made in 1962.

## Files

| File | What it holds |
| --- | --- |
| `extract/ionization.csv` | The species, its first ionization energy in eV as the source gives it, the uncertainty in eV, and the key of the source |

`fetch.py --check` turns the seven numbers into kJ/mol and compares them with the prices that the chapter prints. It computes the differences from oxygen and the two ladders of the bet too, with the lattice enthalpies that the chapter takes from its formula for the size of the ions.

## Uncertainty

- The uncertainties are those of the sources. The database gives none for radon.
- The value for the molecule is the one that the WebBook lists as evaluated. It is the price from the lowest state of the molecule to the lowest state of its ion.
- All seven are prices at 0 K. The chapter compares them with heats at 25 °C. That mixes in a few kJ/mol, and the parts for the free electron cancel.

## Who has read the numbers

The numbers were read by a program and typed once. `fetch.py DIR` reads the six atoms again from the database and compares them. The sum of `ie.csv` in `SHA256SUMS` is that of this answer, and the answer is not kept here. The number for oxygen was read on the page of the WebBook and has no second reading. No person has compared the table with the pages yet.

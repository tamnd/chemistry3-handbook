# Citation

- A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, *NIST Atomic Spectra Database*, version 5.12, 2024. National Institute of Standards and Technology. doi:[10.18434/T4W30F](https://doi.org/10.18434/T4W30F). The pages "Ionization Energies" and "Levels", asked on 2026-12-23.

The book reference is `kramida2024` in `refs/`.

## What it is

The numbers behind Chapter 6 of volume Q1, "Spin and Pauli": what it costs to take the electrons away from an atom one after the other, and the two levels of helium with one electron in 1s and one in 2s. The data lab of the chapter counts with them how many electrons are inside.

## Files

| File | What it holds |
| --- | --- |
| `extract/ionization.csv` | The first ionization energy of the elements from hydrogen to argon, and all further ones of helium, lithium, beryllium, boron and magnesium, in eV as the database prints them, with the uncertainty that it prints |
| `extract/helium-levels.csv` | The lowest level of helium and the levels 1s2s of the triplet and of the singlet, in eV above the lowest one |

The column `mark` has the brackets of the database. A value in round brackets comes from theory, and a value in square brackets was found between or beyond measured ones, or its place against the other levels was found from a fit.

## Uncertainty

All values are known to better than 0.01 eV, but for five of the twelve energies of magnesium, where the database prints 0.019 to 0.06 eV. The chapter prints them with two decimals, so the last digit of those can be wrong by some units. The comparison in the lab needs one part in a hundred.

## Who has read the numbers

A program wrote the files from the answers of the database without typing. `fetch.py DIR` asks again and compares every digit. No person has compared the numbers with the pages yet.

# Citation

- A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, *NIST Atomic Spectra Database*, version 5.12, 2024. National Institute of Standards and Technology. doi:[10.18434/T4W30F](https://doi.org/10.18434/T4W30F). The pages "Ionization Energies" and "Levels", asked on 2026-12-23.

The book reference is `kramida2024` in `refs/`.

## What it is

The numbers behind Chapter 8 of volume Q1, "Helium": what it costs to take one electron away from an atom or ion with two electrons, the same for one electron, and the lowest levels of helium. The data lab of the chapter compares the first list with a formula.

## Files

| File | What it holds |
| --- | --- |
| `extract/ions.csv` | The ionization energies of nine atoms and ions with two electrons, from He to Ca¹⁸⁺, in eV as the database prints them |
| `extract/one-electron.csv` | The ionization energies of the same nuclei with one electron, and of hydrogen, in eV |
| `extract/helium-levels.csv` | The levels of helium up to 1s4p without 1s4f, in eV above the lowest one |

The column `measured` says `no` where the database prints the number in round brackets. Such a number comes from theory. Of the nine ions with two electrons only helium has a number without brackets.

## Uncertainty

The database prints uncertainties below 0.0005 eV for all of them. The chapter prints two or three decimals.

## Who has read the numbers

A program wrote the files from the answers of the database without typing. `fetch.py DIR` asks again and compares every digit. No person has compared the numbers with the pages yet.

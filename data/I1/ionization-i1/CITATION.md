# Citation

- A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, *NIST Atomic Spectra Database*, version 5.12, 2024. National Institute of Standards and Technology. doi:[10.18434/T4W30F](https://doi.org/10.18434/T4W30F). Page "Ionization Energies", asked on 2026-12-23.
- *Selected Values of Chemical Thermodynamic Properties*, National Bureau of Standards Technical Note 270: part 3, D. D. Wagman and others, 1968, doi:[10.6028/NBS.TN.270-3](https://doi.org/10.6028/NBS.TN.270-3); part 6, V. B. Parker, D. D. Wagman and W. H. Evans, 1971, doi:[10.6028/NBS.TN.270-6](https://doi.org/10.6028/NBS.TN.270-6); part 8, D. D. Wagman and others, 1981, doi:[10.6028/NBS.TN.270-8](https://doi.org/10.6028/NBS.TN.270-8).

The book references are `kramida2024`, `wagman1968`, `parker1971` and `wagman1981` in `refs/`.

## What it is

The numbers behind Chapter 1 of volume I1, "The Table as a Map": what the first electron of 50 elements costs, what all outer electrons of groups 3, 13, 14 and 15 cost together, and what three carbonates cost when they lose carbon dioxide.

## Files

| File | What it holds |
| --- | --- |
| `extract/ionization.csv` | For 50 elements: atomic number, symbol, group, the first ionization energy in eV as the database prints it, and the next ones up to the last outer electron where the chapter adds them. The uncertainty is that of the first one. The column `mark` names a value that the database prints in brackets |
| `extract/carbonates.csv` | The part and the printed page of Technical Note 270, the enthalpy of formation at 25 °C in kcal/mol and the entropy in cal/(K mol) of three carbonates, their oxides and carbon dioxide |

A value in round brackets comes from theory, and a value in square brackets was found between or beyond measured ones. Of the first ionization energies only hydrogen has a bracket, and its theory is better than any measurement.

## Uncertainty

- The first ionization energies are known to better than 0.01 kJ/mol. For radon the database prints no uncertainty.
- The sums of three, four and five energies are good to about 1 kJ/mol, with two weaker ones: the later electrons of nitrogen are values in brackets, and the third to fifth electrons of arsenic and bismuth have only two or three decimals.
- The source of the heats says that in general the uncertainty of a value is between 2 and 20 units of its last figure. For lithium carbonate, -290.6 kcal/mol, that is at most 2 kcal/mol, or 8 kJ/mol. The two temperatures that the chapter computes from them are therefore good to perhaps 50 K, before the assumption of a constant heat and entropy is counted.

## Who has read the numbers

A program asked the database and wrote the first file from its answers without typing. `fetch.py DIR` asks again and compares every digit. The heats came from the text layer of the scans, except that of magnesium carbonate, which was read on the image of the page. The oxides, carbon dioxide and the sodium carbonate agree with the table of volume P2 or with the edition of 1982 after a change to kJ. The reader was a program. No person has compared the numbers with the pages yet.

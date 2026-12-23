# Citation

A. Kramida, Yu. Ralchenko, J. Reader and NIST ASD Team, *NIST Atomic Spectra Database*, version 5.12 (2024), National Institute of Standards and Technology, Gaithersburg, MD, <https://doi.org/10.18434/T4W30F>, read on 2026-12-23.

The reference of the book is `kramida2024` in `refs/`.

## What was measured

An ion with one electron is excited, and its electron falls from the second level to the lowest one. The light of this step is measured with a grating or a crystal. Each value has its own paper, which the database names.

## Files

| File | What it holds |
| --- | --- |
| `extract/lines.csv` | Nine measured wavelengths in vacuum, in nm, with the uncertainty where the database gives one. For four ions the database has the two parts of the step apart. `wave_nm` is the stronger part, and `weaker_partner_nm` the other one. The row of sulfur is kept back as a test |
| `extract/theory.csv` | Eleven energies of the same step, to the level 2p with J = 3/2, in eV. They stand in the database as the result of a calculation. Only the line of a figure and one problem use them |

## How the numbers came here

A program took them from the text output of the database. The first line of `SHA256SUMS` is the checksum of this output, read on 2026-12-23. It is one table of the form for lines, with the spectra of the one-electron ions from H I to Fe XXVI, wavelengths in vacuum from 0.05 to 125 nm, and energies in eV. The output is not in this folder. For sodium and boron the database gives one measured value for the two parts together. No person has compared the table with the pages yet. `fetch.py --check` computes the energies again, fits the line of the data lab without sulfur, and compares each measured value with the calculated one.

## Uncertainty

- For lithium, beryllium, magnesium and aluminium the database gives no uncertainty for the measured value. The last digit is then not certain.
- The measured value of magnesium differs from the calculated one by 0.0001 nm, or 0.011 percent. This is more than for its neighbours.

# Citation

The wavelengths: A. Kramida, Yu. Ralchenko, J. Reader and the NIST ASD Team, *NIST Atomic Spectra Database*, version 5.12, National Institute of Standards and Technology, Gaithersburg, Maryland, 2024. doi:[10.18434/T4W30F](https://doi.org/10.18434/T4W30F)

The masses and the units in `fetch.py`: *The 2022 CODATA Recommended Values of the Fundamental Physical Constants*, National Institute of Standards and Technology, <https://physics.nist.gov/cuu/Constants/>.

Both were read on 2026-12-23. The book references are `kramida2024` and `codata2022` in `refs/`.

## What it is

The first four lines of the Balmer series, for light hydrogen and for deuterium, in empty space. They are the numbers behind Chapter 5 of volume Q1. In its data lab the reader finds the mass of the heavy nucleus from them.

## Files

| File | What it holds |
| --- | --- |
| `extract/balmer.csv` | The atom, the upper level, the wavelength of the whole line and its uncertainty, and the observed wavelength with its uncertainty where the database has one |
| `extract/red-line-one-part.csv` | One fine part of the red line, from the lower level 2p 3/2 to the upper level 3d 5/2, as it was observed in both atoms |

Each line of hydrogen has several fine parts. The database gives one row for the whole line, with an average over the parts. `wavelength_nm` is that average as computed from the measured energy levels (the column "Ritz wavelength"). `observed_nm` is the wavelength of a measured line. The two agree within the uncertainties, with one exception: for deuterium and $n = 5$ they differ by 0.00023 nm, a little more than the two uncertainties together.

The averages of the two atoms are not made in the same way. For deuterium the level $n = 2$ of the database is the average of its fine levels, each counted with its number of states. For hydrogen it lies 0.000006 eV above this average. The masses that come from `balmer.csv` feel it, and those from `red-line-one-part.csv` do not.

`fetch.py --check` computes the lines from the constants, and every number that the chapter prints about them.

## Uncertainty

The database gives an uncertainty for each value, and the table has it. The red line is the worst one, with 0.0007 nm for hydrogen and 0.0009 nm for deuterium, because its fine parts lie farthest apart.

## Who has read the numbers

The numbers were read by a program and typed once. `fetch.py DIR` reads them again from the database and compares them. The sums of `lines-H.txt` and `lines-D.txt` in `SHA256SUMS` are those of the answers of the first reading, and the answers are not kept here. No person has compared the table with the pages yet.

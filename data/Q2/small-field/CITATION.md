# Citation

Made for Chemistry 3.0, Q2, Chapter 9, in December 2026, with RDKit 2026.9.3 (MMFF94), xtb 6.7.1 (GFN2-xTB) and PySCF 2.15.1. *Nothing here is measured*. The way MMFF94 is built into RDKit is in `tosco2014`, <https://doi.org/10.1186/s13321-014-0037-3>, and the method GFN2-xTB is in `bannwarth2019`, <https://doi.org/10.1021/acs.jctc.8b01176>.

`raw/make.py` makes all tables again. It holds one length or angle at a value, looks for the lowest energy of all the rest, and does so for each method on its own. The force field gives its energy as a sum, so each table has the sum and its parts.

## Files

| File | What it holds |
| --- | --- |
| `extract/butane.csv` | butane with the middle turn held at 0 to 180° in steps of 15° |
| `extract/butane-valleys.csv` | the two valleys of butane, with nothing held |
| `extract/ethane-stretch.csv` | ethane with the distance of the carbon atoms held |
| `extract/ethane-twist.csv` | ethane with the turn held at 0 to 60° |
| `extract/propane-bend.csv` | propane with the angle of the carbon atoms held |
| `extract/cyclohexane.csv` | chair, twist and boat of cyclohexane |
| `extract/shapes.csv` | the places of the atoms for the shapes that the chapter draws, in ångström |
| `extract/constants.csv` | the constants that MMFF94 uses for butane, in its own units |
| `extract/kinds.csv` | the kind of each atom and its charge by MMFF94 in 13 molecules |
| `extract/times.csv` | the time for one energy with its slope, for chains of carbon atoms, on one thread |

Energies are in kJ/mol for the force field and in hartree for GFN2-xTB. The energy of a force field has its own zero. Only differences for one molecule mean something.

## Uncertainty

- `fetch.py --check` adds up the terms and computes the fits of the chapter again.
- The energy of GFN2-xTB is printed to 0.0000001 hartree, 0.0003 kJ/mol. The search for the lowest shape stops when the gain is smaller than this.
- The search for MMFF94 stops at once when it begins on a point of full symmetry, though this point may be a pass and no valley. The first run had this fault at some angles. So each search now begins with a small shake, and the lowest of four searches counts.
- Against the turn of butane from measured data (`data/O1/turning-curves`) GFN2-xTB is too high by 4 kJ/mol at 0° and too low by 4 at 120°. MMFF94 is too high by 5 at 0° and by 1 at 120°.
- The times are from a server that did other work, too. They show the order of size and no more.

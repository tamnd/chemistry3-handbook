# Citation

Bands of chlorine, bromine and iodine: R. Atkinson, D. L. Baulch, R. A. Cox, J. N. Crowley, R. F. Hampson, R. G. Hynes, M. E. Jenkin, M. J. Rossi and J. Troe, *Evaluated kinetic and photochemical data for atmospheric chemistry: Volume III, gas phase reactions of inorganic halogens*, Atmospheric Chemistry and Physics 7, 981 to 1191 (2007). doi:[10.5194/acp-7-981-2007](https://doi.org/10.5194/acp-7-981-2007). The tables are on pages 1157 (chlorine), 1174 (bromine) and 1189 to 1190 (iodine).

Bromine from 510 nm on, and at 420 nm: the values that the evaluation of the Jet Propulsion Laboratory recommends (2011), from the data file of the spectral atlas below. The evaluation itself was not opened.

Band of fluorine: R. K. Steunenberg and R. C. Vogel (1956), doi:[10.1021/ja01586a007](https://doi.org/10.1021/ja01586a007), from the data file of the *MPI-Mainz UV/VIS Spectral Atlas*: H. Keller-Rudek, G. K. Moortgat, R. Sander and R. Sörensen, Earth System Science Data 5, 365 to 373 (2013). doi:[10.5194/essd-5-365-2013](https://doi.org/10.5194/essd-5-365-2013).

Atoms: *NIST Chemistry WebBook*, NIST Standard Reference Database Number 69; for astatine S. Rothe and others (2013), doi:[10.1038/ncomms2819](https://doi.org/10.1038/ncomms2819), and D. Leimbach and others (2020), doi:[10.1038/s41467-020-17599-2](https://doi.org/10.1038/s41467-020-17599-2).

The book references are `atkinson2007`, `kellerrudek2013`, `linstrom2026`, `rothe2013` and `leimbach2020` in `refs/`.

## What it is

How strongly the vapours of the four halogens take light, from the ultraviolet to the red, at 298 K. The top of each band gives the gap that Chapter 11 of volume I1 uses. The table of the atoms is for the lab with the forecast for astatine.

## Files

| File | What it holds |
| --- | --- |
| `extract/bands.csv` | The gas, the wavelength in nm, the cross section in units of 10^-20 cm2 for one molecule, and the source. It is a selection: one row every 10 nm, and the row at the top of the band |
| `extract/atoms.csv` | The period, the ionization energy and the electron affinity of five atoms, in eV |

## One row from another table

The printed table of bromine goes 64.2, 65.1, 67.7, 60.8, 60.1 at 410, 415, 420, 425 and 430 nm. The comment under the table says that the values were computed from a smooth expression. A smooth curve cannot do what the rows at 420 and 425 nm do. The table of the Jet Propulsion Laboratory, in the spectral atlas, has the same numbers as the paper before and after, and 64.5 and 62.8 at these two places. So we take the two rows of the paper for slips of the printer, and our row at 420 nm is the one of the atlas. The row at 425 nm is not in the selection.

## Uncertainty

- The paper gives its cross sections for calculations about the air. Different measurements of one band agree within some percent near the top and less well at the foot.
- "Gap" is the energy at the top of the band here. The chapter says so. A computed distance between two orbitals is another number.
- For chlorine and bromine several bands lie on top of each other, and the table is their sum.

## Who has read the numbers

- A program took the tables of the paper from its text layer, and a second look at the text corrected two rows of chlorine. `fetch.py --check` compares the rows of chlorine from 270 nm on with the expression that the paper prints. They agree. For iodine there is no such check.
- `fetch.py DIR` compares the rows of fluorine, and those of bromine from 350 nm on, with the files of the atlas.
- The reader was a program. No person has compared the tables with the pages yet.

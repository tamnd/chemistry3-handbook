# Citation

Eight salts with the lattice of rock salt: the charge of the ions, the edge of the unit cell and the melting point. S14, Chapter 2, uses them in the data lab `lab:giv-eight-salts` and in a figure.

| Reference in `refs/` | What we took | Where |
| --- | --- | --- |
| `swanson1953a` | edge of KBr, KCl, NaF, CaO, MgO | Circular 539 of the National Bureau of Standards, Volume I, <https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular539v1.pdf> |
| `swanson1953` | edge of NaCl | the same, Volume II |
| `swanson1955` | edge of AgBr and AgCl | the same, Volume IV, <https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular539v4.pdf> |
| `robie1995` | melting points of six salts, in kelvin | Bulletin 2131 of the U.S. Geological Survey, <https://pubs.usgs.gov/bul/2131/report.pdf>, the page of each substance |
| `schneider1963` | melting points of CaO and MgO, in degrees Celsius | Monograph 68 of the National Bureau of Standards, <https://nvlpubs.nist.gov/nistpubs/Legacy/MONO/nbsmonograph68.pdf>, the values with an asterisk |

## Files

| File | What it holds |
| --- | --- |
| `extract/salts.csv` | one line for each salt, with the printed pages. The edge is in angstroms, 1 angstrom = 100 pm. The distance between two neighbours is half of the edge |
| `typed-again/salts.csv` | the second reading |

## Two readings

The first reading was from pictures of the pages, and the second one from the text layer of the PDF. The edge of NaCl is the value that volume P1 of this handbook already uses, and Volume II was not read again. The same program made both readings, so this check is weaker than two separate readers. No person has compared the table with the pages yet. `fetch.py --check` compares the density from the cell with the volume of a mole in Bulletin 2131 for four salts.

## Uncertainty

- The edges have four or five digits, and a change of one or two units in the last digit changes nothing in this chapter. Table 37 of Volume I has 4.6344 angstroms for NaF as the mean of the last five lines, and the text beside it has 4.6342 at 25 °C.
- The melting points of the six salts with one charge are given to 1 K or better, without an error.
- The oxides are much less sure. Monograph 68 lists values for MgO from 2150 to 2852 °C and says that the state of knowledge is confused. It prefers 2852 °C for MgO and 2614 °C for CaO, on the temperature scale of 1948. The original papers have 2800 and 2572 °C.

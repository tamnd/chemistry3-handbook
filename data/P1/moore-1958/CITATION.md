# Citation

Charlotte E. Moore, *Atomic Energy Levels as Derived from the Analyses of Optical Spectra*, Volume III, Circular 467 of the National Bureau of Standards, Washington 1958, Table 34, "Ionization Potentials", pages XXXIV and XXXV. The file is <https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular467v3.pdf>, and the table is on its pages 38 and 39.

The reference of the book is `moore1958` in `refs/`.

## What was measured

Most values come from lines of light. The lines of one kind of atom form series that crowd together toward a limit, and at the limit the electron is free. The wave number of the limit was changed to volts. Section 5.1 of the report (page VIII) names the factor: 0.00012395 volt for one cm⁻¹, from Birge 1941. It also says that this table replaces those of Volume I (1949) and Volume II (1952).

An ionization potential of 5.138 volts is the same as an ionization energy of 5.138 eV.

## Files

| File | What it holds |
| --- | --- |
| `extract/table-34.csv` | The columns I and II of the table for 75 elements: Z from 1 to 57 and from 72 to 89. I is the first ionization potential of the atom in volts, II is that of the ion with one charge. An empty cell is empty in the table |
| `typed-again/table-34.csv` | The second typing |

The rare earths from 58 to 71 and the elements after 89 were left out by us. The trailing zeros are those of the table, because they say how many digits its author trusted.

## Two typings

A program that reads images typed the two columns two times, from enlarged pictures of the pages. The second typing was made without a look at the first. All cells are the same. The same kind of program made both, so this check is weaker than two separate readers. The decimal point of the second potential of vanadium (14.65) looks a little like a comma. No person has compared the table with the pages yet.

A stronger check is in `fetch.py`. For 19 of the first 20 elements the typed first potential, with the factor of today, is the value of the NIST Atomic Spectra Database to 0.0015 eV. Chlorine is the exception, see below.

## Uncertainty

- The factor of today is 0.000123984, and it is 0.028 percent larger than the one of 1941. So nearly all values are too low by this part: hydrogen has 13.595, and today it is 13.598.
- The number of digits is the only sign of the uncertainty in this table.
- Where the limit of a series was only estimated, the values differ more from those of today: chlorine 13.01 (today 12.968), bromine 11.84 (11.814), arsenic 9.81 (9.789), germanium 7.88 (7.899).
- Antimony has 8.639, with three digits after the point, and today it is 8.608.

No misprint was found in the two columns.

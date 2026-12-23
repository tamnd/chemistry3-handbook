# Citation

- D. D. Wagman, W. H. Evans, V. B. Parker, I. Halow, S. M. Bailey and R. H. Schumm, *Selected Values of Chemical Thermodynamic Properties: Tables for the First Thirty-Four Elements in the Standard Order of Arrangement*, National Bureau of Standards Technical Note 270-3, Washington, D.C., January 1968. doi:[10.6028/NBS.TN.270-3](https://doi.org/10.6028/NBS.TN.270-3)
- E. Theilig, *A Primer on Sulfur for the Planetary Geologist*, NASA Contractor Report 3594, September 1982. <https://ntrs.nasa.gov/citations/19820025583>

The book references are `wagman1968` and `theilig1982` in `refs/`.

## What it is

The numbers behind Chapter 10 of volume I1, "Oxygen and Sulfur": the bonds of the two elements, the heat of each step from sulfur to sulfuric acid, the viscosity of liquid sulfur, and the mean length of its chains.

## Files

| File | What it holds |
| --- | --- |
| `extract/heats.csv` | The printed page, the enthalpy and the Gibbs energy of formation at 25 °C in kcal/mol and the entropy in cal/(K mol) |
| `extract/viscosity.csv` | The printed page, the temperature in °C and the viscosity in poise (1 poise is 0.1 Pa s), from 115.6 to 315.5 °C |
| `extract/chains.csv` | The printed page, the temperature in kelvin and the mean number of S8 units in one open chain |

The first rows of the viscosity table, for liquid below its melting point, are left out.

## Uncertainty

- The source of the heats says that in general the uncertainty of a value is between 2 and 20 units of its last figure. Sulfur hexafluoride is printed as -289 without a decimal, so its bond is good to a few kJ/mol.
- The viscosity is the table of Bacon and Fanelli of 1943, taken over by Tuller in 1954 and by the report in 1982. We opened the report only. Between 158.9 and 162.8 °C the value jumps by a factor of a thousand, and the table has no point between.
- The chain lengths are no measurement. They come out of the theory of rings and chains, fitted to what was measured. A paper of 2026 with X-rays finds many more open chains near the melting point than this theory (`benmore2026` in `refs/`).
- The program reads 16 kJ/mol for one more ring out of two rows of the table of chains, those of 400 and 428 K. Most other pairs of rows below 432 K give 14 to 18.

## Who has read the numbers

One reader took all numbers from the images of the pages, and read them a second time against the images. The second reading found one wrong digit, in the row of 490 K, and it was repaired. The reader was a program. No person has compared the tables with the pages yet.

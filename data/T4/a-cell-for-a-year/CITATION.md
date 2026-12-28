# Citation

**Made up.** Nobody measured these cells, and no works has them. A small model gives the numbers, and each reading then gets a small error of chance. The prices are invented. Cite the set as "our own model of a row of cells, Chemistry 3.0, data set a-cell-for-a-year". Do not use it as evidence about a real works.

We looked for an open set of monthly readings of a works with membrane cells and found none.

## What it is

A row of 160 cells with one current through all of them, for twelve months: the voltage of one cell, the current in thousand amperes, the hours with current, the tonnes of caustic soda, and the price of one megawatt-hour in euros. `extract/a-cell-for-a-year.csv` has 12 rows.

The model: a cell takes 3.01 V at 16 kA and gets worse by 3 mV and 0.05 percent of the current in each month. From May on calcium in the salt water adds 37 mV and takes 0.95 percent of the current in each month. In October all membranes are new. In August the row runs at 13 kA, and each thousand amperes less takes 37 mV off. The tonnes follow from Faraday's law. The one number from outside is the Faraday constant, 96 485.33 C/mol, from the constants of NIST (list of 2018, <https://physics.nist.gov/cuu/Constants/archive.html>, `nist2026f` in `refs/`); the molar mass of sodium hydroxide is 39.997 g/mol. No other number of the set is from a source.

`fetch.py --check` makes the table again and tests the sums of the lab `lab:brn-a-cell-for-a-year`.

## Uncertainty

The errors of chance have a standard deviation of 2 mV and 0.06 percent of the current, before the numbers are rounded. The seed of the program is fixed, so the table is always the same. All these numbers are chosen.

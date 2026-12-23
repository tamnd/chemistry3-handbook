# Citation

M. W. Chase, Jr., *NIST-JANAF Thermochemical Tables*, fourth edition, *Journal of Physical and Chemical Reference Data*, Monograph 9, 1998. On the web: https://janaf.nist.gov, https://doi.org/10.18434/T42S31, read on 2026-12-23. The book reference is `janaf1998`.

## What it is

Sixteen rows for each of seven gases that Chapters 3 and 13 of volume P3 need, from the text files of the tables:

| Gas | Table | Gas | Table |
| --- | --- | --- | --- |
| N2 | N-023 | CO | C-093 |
| H2 | H-050 | CO2 | C-095 |
| NH3 | H-083 | H2O | H-064 |
| O2 | O-029 | | |

`extract/gases.csv` has for each temperature in K the heat capacity at constant pressure in J/(K mol), the enthalpy counted from 298.15 K in kJ/mol, the enthalpy of formation in kJ/mol, and the logarithm (base 10) of the equilibrium constant of formation. The gases are ideal gases at 1 bar.

A program took the rows from the text files, and nobody typed them. The text files have more rows and more columns. They are not copied here.

## Uncertainty

- The tables give an uncertainty for the enthalpy of formation at 298.15 K on their pages. These rows do not have it. CODATA gives 0.35 kJ/mol for ammonia, 0.13 kJ/mol for carbon dioxide and 0.04 kJ/mol for water [`cox1989`].
- The value for ammonia here is -45.898 kJ/mol, and CODATA has -45.94. A calculation must stay with one table from the first line to the last.
- The values above 1500 K come from the energy levels of the molecule, as light shows them, and not from a calorimeter.

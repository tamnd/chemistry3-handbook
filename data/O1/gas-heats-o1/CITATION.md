# Citation

P. J. Linstrom and W. G. Mallard (editors), *NIST Chemistry WebBook*, NIST Standard Reference Database Number 69, <https://webbook.nist.gov/chemistry/>, read on 2026-12-23. The book reference is `linstrom2026` in `refs/linstrom2026.yaml`. The WebBook names the author and the year of each value. We did not open these papers.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/gases.csv` | Every heat of formation of the gas at 298 K that the WebBook lists for 27 molecules of volume O1, in kJ/mol, with its error, its method and its first author |
| `extract/liquids.csv` | For cyclobutane and cycloheptane, which have no value for the gas: the heats of formation of the liquid and the heats of vaporization |

`fetch.py` reads both files from the pages. Nothing was typed by hand. The table `data/O1/heats-o1` of Chapter 10 comes from the same pages and has the alkenes of that chapter. Where both tables have a molecule, they have the same values.

## Which value the books use

The volume uses one value for each molecule, and `figs/O1/_o1_numbers.py` has it. For ethane, propane, butane, 2-methylpropane and pentane it is the first row of the file. For cyclopropane it is 53.3 kJ/mol (Knowlton and Rossini 1949), for cyclohexane −123.1 kJ/mol (Prosen and co-authors 1946), and for cyclobutane 26.6 kJ/mol, the middle of the sums from 26.2 to 27.0. For cycloheptane it is the sum of −156.4 and 38.5 kJ/mol.

## Uncertainty

- The WebBook prints errors of 0.3 to 2 kJ/mol. Two groups differ by about 1 kJ/mol for the open chains, and by 9 kJ/mol for 1-bromopropane.
- Two old values are far from all others: 39.3 kJ/mol for cyclopropane (1950, from its reaction with hydrogen bromide) and −70.2 kJ/mol for oxirane (1937). The volume does not use them.
- The liquid of cycloheptane has a value of 1901 that is 13 kJ/mol away from the others.
- The gas values of cyclobutane and cycloheptane are sums of two measurements. The gas of cyclobutane comes to 26 to 27 kJ/mol. For cycloheptane the newer values give −117 to −121 kJ/mol.

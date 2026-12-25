# Citation

P. J. Linstrom and W. G. Mallard (editors), *NIST Chemistry WebBook*, NIST Standard Reference Database Number 69, <https://webbook.nist.gov/chemistry/>, read on 2026-12-24. The book reference is `linstrom2026` in `refs/linstrom2026.yaml`. The WebBook names the author and the year of each value. We did not open these papers.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/gases.csv` | Every heat of formation of the gas at 298 K that the WebBook lists for the 43 molecules, radicals and atoms of Chapter 2 of volume O3, in kJ/mol, with its error, its method and its first author: open chains, branched alkanes, rings, molecules with two rings, the pieces that are left when one hydrogen is taken away, and water with its two pieces |
| `extract/liquids.csv` | For cyclobutane, cycloheptane and cyclononane, which have no value for the gas: the heats of formation of the liquid and the heats of vaporization |

`fetch.py` reads both files from the pages. Nothing was typed by hand. Some of the molecules are in `data/O1/gas-heats-o1` too, from the same pages and with the same values.

## Which value the chapter uses

One value for each molecule stands in `figs/O3/_o3_02.py`. For most molecules it is the newest value with an error. For cyclopropane it is 53.3 kJ/mol (Knowlton and Rossini 1949), for cyclohexane −123.1 kJ/mol (Prosen and co-authors 1946). For cyclobutane it is 26.6 kJ/mol, the middle of the sums from 26.2 to 27.0. For cycloheptane it is the sum of −156.4 and 38.5 kJ/mol, and for cyclononane the sum of −182.7 and 49.7 kJ/mol.

## Uncertainty

- The WebBook prints errors of 0.3 to 2 kJ/mol for the alkanes and the single rings, and up to 8 kJ/mol for the radicals.
- Cyclopropane has a second value of 39.3 kJ/mol, from 1950. It is 14 kJ/mol away from the first, and the heat of combustion of cyclopropane agrees with the first. The chapter takes the first and says why. The data lab asks what the second would do.
- Bicyclo[4.1.0]heptane has two values that differ by 9 kJ/mol. The chapter says so.
- Bicyclo[2.1.0]pentane has one value, without a printed error.
- The liquid of cycloheptane has a value of 1901 that is 10 to 13 kJ/mol away from the others.

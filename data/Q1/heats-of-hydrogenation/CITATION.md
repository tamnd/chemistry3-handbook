# Citation

P. J. Linstrom and W. G. Mallard (editors), *NIST Chemistry WebBook*, NIST Standard Reference Database Number 69, <https://webbook.nist.gov/chemistry/>, read on 2026-12-23. The book reference is `linstrom2026` in `refs/linstrom2026.yaml`. The WebBook names the authors and the year of each value. We did not open these papers.

## What it holds

`extract/gases.csv` has every heat of formation of the gas at 298 K that the WebBook lists for nine molecules, in kJ/mol, with its error, its method and its first authors. `fetch.py` reads it from the pages. Nothing was typed by hand.

## Which value the chapter uses

The dictionary `USED` in `fetch.py` has one value for each molecule. For but-1-ene, buta-1,3-diene and butane all three come from one work of 1951, so that errors which the three share cancel in the differences. For butane the newer value of 1972 is −125.6 kJ/mol, and volume O1 uses that one. With it the gain of butadiene is 15.5 kJ/mol (O1 prints 15.6, from rounded steps), and with the value of 1951 it is 17.0 kJ/mol.

## Uncertainty

- The errors that the WebBook prints are 0.6 to 1 kJ/mol for the first seven molecules. So a heat of hydrogenation is good to about 1 kJ/mol, and the gain of butadiene to about 2 kJ/mol.
- For naphthalene the WebBook gives the average of seven values, 150 kJ/mol, with an error of 10 kJ/mol. For trans-decalin the error is 2.3 kJ/mol.

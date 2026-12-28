# Citation

P. J. Linstrom and W. G. Mallard (editors), *NIST Chemistry WebBook*, NIST Standard Reference Database Number 69, <https://webbook.nist.gov/chemistry/>, read on 2026-12-28. The book reference is `linstrom2026` in `refs/linstrom2026.yaml`. The WebBook names the author and the year of each value. We did not open these papers.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/heats.csv` | Single heats of formation at 298 K, in kJ/mol, with the printed error and the first author: ethene, 1,3-butadiene and cyclobutene as gases, and cyclobutane as a liquid with its heats of vaporization |

`fetch.py` reads the file from the four pages. Nothing was typed by hand. The four molecules are the ones of Chapter 11 of volume P9. Cyclobutane is also in `data/O3/ring-heats`, from the same page.

## Which value the chapter uses

- Ethene: 52.45 kJ/mol, the middle of the two values.
- 1,3-Butadiene: 110.35 kJ/mol, the middle of the two values.
- Cyclobutene: 157 kJ/mol, the only value.
- Cyclobutane: 26.6 kJ/mol, the middle of the sums from 26.2 to 27.0. The WebBook has no value for the gas, so this is our sum of the liquid and the vaporization.

## Uncertainty

- The two values of butadiene differ by 3.1 kJ/mol, more than their printed errors of 0.79 and 0.96. One of them must have an error that its authors did not see.
- Cyclobutene has one value with an error of 2 kJ/mol, and no second group to compare with.
- For cyclobutane the pages print an error at one of the values only. The spread of the sums is 0.8 kJ/mol.
- So the heat of two ethene to cyclobutane is about −78 ± 1 kJ/mol, and the heat of cyclobutene to butadiene is about −47 ± 3 kJ/mol.

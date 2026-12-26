# Citation

P. J. Linstrom and W. G. Mallard (editors), *NIST Chemistry WebBook*, NIST Standard Reference Database Number 69, <https://webbook.nist.gov/chemistry/>, read on 2026-12-24. The book reference is `linstrom2026` in `refs/linstrom2026.yaml`. The WebBook names the authors and the year of each value. We did not open these papers. Of the paper of 1936 we read the record (`refs/kistiakowsky1936.yaml`).

## What it holds

- `extract/hydrogenation.csv`: the enthalpy of reaction with hydrogen for twelve molecules with one to four double bonds, as the WebBook lists it, in kJ/mol. One row is one measurement, with its error, its first authors and its comment. `printed_first_kJ_mol` is the value that the authors printed, where the WebBook gives a later correction.
- `extract/formation.csv`: every heat of formation of the gas at 298 K that the WebBook lists for six molecules, in kJ/mol, with its error, its method and its first authors.

`fetch.py` reads both from the pages. Nothing was typed by hand.

## Which value the chapter uses

The dictionaries `USED` and `GAS` in `fetch.py` have one value for each molecule. The three rings of six carbon atoms come from one work of 1936 (gas, 355 K, corrected in 1970), and so do the rings of seven from one of 1939. The rings of eight were measured in acetic acid, two of them in 1957 and two in 1973. Hexa-1,3,5-triene was measured in acetic acid as well, so a gap that uses it as the ruler compares a liquid with a gas. The chapter says so.

## Uncertainty

The WebBook prints errors of 0.1 to 1.4 kJ/mol for the values that the chapter uses. Two laboratories differ by more than that: for cyclohexene the values go from 113 to 122 kJ/mol. For naphthalene the heat of formation is the average of seven values, 150 kJ/mol, with an error of 10 kJ/mol.

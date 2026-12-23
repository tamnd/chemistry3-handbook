# Citation

Boiling points at normal pressure of 30 alcohols, ethers and alkanes, and the heats of formation of three gases at 25 °C. Read on 2026-12-23 in the NIST Chemistry WebBook, NIST Standard Reference Database Number 69, https://webbook.nist.gov/chemistry/, reference `linstrom2026`.

## Files

`extract/boiling.csv` has one row for each substance, and `extract/heats.csv` has ethane, ethoxyethane and oxirane for the sum of the strain in Chapter 13 of O1.

| Column | What it holds |
| --- | --- |
| `substance` | the systematic name |
| `page` | the number of the page in the WebBook, which is the CAS number without its lines |
| `kelvin` or `heat_of_formation` | the value, in K or in kJ/mol |
| `uncertainty` | the number after ± on the page, empty when the page has none |
| `method` | `AVG` for a mean of several measurements that NIST made, `Cm` for a calorimeter, `Review` for a review |
| `authors` | the authors and the year, when the value has one source |

A program (`fetch.py`) took the values from the pages, and nobody typed them.

## Which value is used

For the boiling points it is the mean of NIST. The page of methoxymethane has no mean, and we take the first of its values. The others are 248.25, 248.3 and 249.2 K. For the heats of formation we take values that have an uncertainty or a review behind them.

## Uncertainty

- Most of the means are good to 1 K or better. Hexan-1-ol, undecane, dodecane and heptan-1-ol have 2 K, decan-1-ol has 3 K and nonan-1-ol has 9 K. So the last gap of the table, 37 K, can be wrong by some kelvins.
- For ethoxyethane the three authors give −252.7, −252.2 and −244 kJ/mol. The strain of oxirane, 115.6 kJ/mol, depends on this choice by some kJ/mol.

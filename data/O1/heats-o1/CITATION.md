# Citation

Heats of formation of 21 gases at 25 °C: alkanes, the alkenes that hydrogen turns into them, two bromides and hydrogen bromide. Read on 2026-12-23 in the NIST Chemistry WebBook, NIST Standard Reference Database Number 69, https://webbook.nist.gov/chemistry/, reference `linstrom2026`. The WebBook collects the values, and each has its own authors.

## File

`extract/heats.csv` has one row for each value on the 21 pages.

| Column | What it holds |
| --- | --- |
| `substance` | the systematic name |
| `heat_of_formation` | the value for the gas in kJ/mol |
| `uncertainty` | the number after ± on the page, in kJ/mol, empty when the page has none |
| `method` | the short word of the WebBook: `Ccb` and `Ccr` for a calorimeter with a burning sample, `Cm` for another calorimeter, `Chyd` for a reaction with hydrogen, `Eqk` for an equilibrium, `Review` for a review, `N/A` when NIST made the value from the liquid |
| `authors` | the authors and the year as the WebBook prints them |
| `used` | `yes` for the one value of each substance that Chapter 10 of O1 uses |

A program (`fetch.py`) took the values from the pages, and nobody typed them. The chapter prints them with one digit after the point.

## Which value is used

We take the pairs that belong together where the page lets us choose. For the alkanes with two to four carbon atoms it is Pittam and Pilcher 1972 or the review of Manion 2002, for the bromides Bjellerup 1961, and for cyclohexane the value with an uncertainty.

## Uncertainty

- The numbers after ± are those of the authors. The WebBook does not say for all of them which share of the cases they cover.
- The authors do not always agree. For butane there are −125.6 and −127.1 kJ/mol, and for 1-bromopropane −92.0 and −82.9. The difference between two authors is larger than the uncertainty of each. All values are in the file.
- 2-Bromopropane is the lower bromide for each pair of authors, by 3.6 to 15.6 kJ/mol. So the direction is safe and the number is not.

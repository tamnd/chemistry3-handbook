# Citation

N. Salahudeen and A. A. Rasheed, "Kinetics and thermodynamics of hydrolysis of crystal violet at ambient and below ambient temperatures", *Scientific Reports* **10**, 21929 (2020). doi:[10.1038/s41598-020-78937-4](https://doi.org/10.1038/s41598-020-78937-4).

The book reference is `salahudeen2020` in `refs/salahudeen2020.yaml`.

## What was measured

The violet ion of the dye crystal violet takes up a hydroxide ion and loses its colour. The authors mixed the dye, 26.35 × 10⁻⁶ mol/L at the start, with sodium hydroxide of 0.008, 0.016 and 0.024 mol/L, at 21 and at 6 °C, and read the absorbance at 565 nm every 30 s. The hydroxide is in excess, 300 to 900 times. The slope of −ln(C/C0) against the time is the constant k′ of each mixture.

This is a data set to analyse, and not a recipe.

## Files

`extract/rate-constants.csv` is Table 1. `fetch.py` reads it from the page of the table, so nobody typed it.

| Column | What it holds |
| --- | --- |
| `temperature_C` | 21 or 6 |
| `hydroxide_mol_per_L` | Sodium hydroxide at the start |
| `k_per_min` | The constant k′ of the mixture, in 1/min |

At 6 °C the authors did not determine the constant for 0.008 mol/L.

## Uncertainty

- Table 1 has no errors. The text gives "1.38%" as the error of four repeats of one experiment, and it does not say if this is the scatter of the readings or of the constants.
- Three points do not decide between a straight line with a foot, k′ = 0.0627 + 10.44 c, and a power, k′ = 4.06 c^0.690. The line misses the points by 0.0002 1/min at the most, and the power by 0.004.

## What we do not take over

- The paper gets the order in hydroxide from the two upper concentrations only: 0.76 at 21 °C and 0.62 at 6 °C. The three points at 21 °C give 0.69.
- The paper takes the constant half-life of a run as the *overall* order one, and gives the dye the order 1 − 0.76 = 0.24. With hydroxide in excess, a constant half-life says that the order in the *dye* is one.

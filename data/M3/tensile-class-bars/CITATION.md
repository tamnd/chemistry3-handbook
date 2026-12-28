# Citation

B. Schuster, E. Cazares, E. Tarin and O. Wodo, "FAIR Train: tensile testing data", Zenodo, dataset (2026). doi:[10.5281/zenodo.23424130](https://doi.org/10.5281/zenodo.23424130).

The book reference is `schuster2026` in `refs/schuster2026.yaml`.

## What was measured

A course on materials at the University of Texas at El Paso pulled eleven flat bars of metal in a machine in October 2025. The names of the sheets give the rule, ASTM E8, and the gauge length, 50 mm. For each bar there is one workbook. Its first sheet is the card of the class: width, thickness, largest load, modulus, yield, and the distance of two marks after the test, which stood 50 mm apart before it. Its second sheet has some thousand readings of the load, the way of the grips, the gauge on the bar and the time.

The names say 1018, 4130, brass, copper and aluminium. The alloy of the brass, the copper and the aluminium, and the treatment of any bar, are not given.

## Files

`fetch.py` reads the eleven workbooks and writes both files. Nobody typed a number.

| File | Column | What it holds |
| --- | --- | --- |
| `bars.csv` | `width_mm`, `thickness_mm` | the size of the bar before the test |
| | `largest_load_n` | the largest load in newtons |
| | `class_modulus_mpa`, `class_yield_mpa` | what the class wrote down |
| | `marks_after_mm`, `area_after_mm2` | the distance of the marks and the smallest cross section after the test |
| `curves.csv` | `seconds`, `load_n`, `grips_mm`, `gauge_mm` | time, load, way of the grips, reading of the gauge |

The readings after the bar was in two are left out: a curve ends two readings before the load has fallen to half of its largest value.

## Uncertainty

- **The modulus is not a value of the metal.** The slope of one curve changes with the range that you fit. For the first bar of steel 4130 it is 199 GPa between 2 and 15 percent of the largest load, and 327 GPa between 30 and 45 percent. Two bars of the same name differ by up to 70 percent.
- **Strength and yield.** Bars of the same name differ by up to 25 percent in strength and 29 percent in yield, both in the two bars of copper. The sheets give no error of a reading.
- **The end of the curve.** The gauge sees only the piece on which it sits. In the two bars of steel 1018 it ends near 3 percent, while the marks moved apart by 13 and 14 percent. That the neck formed outside the gauge is our own guess.
- Our own values are computed from all readings. The extract is thinner, and with it the modulus, the yield and the areas change by less than one unit of the last digit that the book prints.

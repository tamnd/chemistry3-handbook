# Citation

M. Saunois and 68 colleagues, *Global Methane Budget 2000-2020*, Earth System Science Data 17, 1873-1958 (2025), <https://doi.org/10.5194/essd-17-1873-2025>, Table 3 as the file `essd-17-1873-2025-t03.xlsx` of the journal.

The book reference is `saunois2025` in `refs/saunois2025.yaml`.

## What it holds

`extract/budget.csv` has one line for each number: the period, the row, the kind of the row, the way of counting, the mean, and the lowest and the highest study. The unit is Tg of methane a year, which is one million tonnes a year.

- `below` is "bottom-up" in the paper: single sources are added up. `above` is "top-down": the sources are computed backward from the methane that was measured in the air.
- The kind `source` marks the five groups that add up to `sources`. `detail` is a part of a group, `part-sum` a sum over some of the groups. The growth in the air is `measured`, and it stands in the column `above`.
- The rows with three periods are complete except for the details, for which only the way from below has numbers.

## Uncertainty

- Low and high are the lowest and the highest study. They are no standard deviation. When very few studies went in, the range is narrow for this reason.
- Each row is rounded, and is a mean over its own set of studies. So the groups do not add up to the printed sum to the last digit.
- For the sum of the sinks from above, 2010 to 2019, the paper prints 554 with the range 520 to 567 in one row and 550 to 567 in another. We took 520 to 567, because its two parts, 485 to 532 and 35, give this range.

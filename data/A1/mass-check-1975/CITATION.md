# Citation

NIST/SEMATECH, *e-Handbook of Statistical Methods*, Sections 2.3.5.2.1 and 2.3.5.2.2, <https://doi.org/10.18434/M32189>. The reference of the book is `nistcontrol2012`. The file is <https://www.itl.nist.gov/div898/handbook/datasets/MASS.DAT>. It names Carroll Croarkin as the person who gave the data.

## File

`extract/values.csv` has 217 rows in the order of the file.

- `year`: the date as a year with three decimals. The file has 75.884, and the table has 1975.884.
- `value_mg`: the check standard, in milligrams. It is the difference of two reference kilograms as the calibration design gives it, written as a correction to 1000 g.

The file has four more columns. Three of them have the same number in all rows (standard 41, balance 12, design 41), and one is the standard deviation inside each calibration. We left them out. `fetch.py --write` computes the table from the file. No number was typed.

## The unit

The page of the handbook gives the standard deviation as 0.03065 mg. The two programs beside the page write "micrograms" on the axis of the same numbers. We take milligrams, as the page does. The data lab of Chapter 14 of Volume A1 asks the reader to decide.

## Two more slips in the handbook

- The page says that the limits come from 117 calibrations between 1975 and 1985. The file has 99 values before 1985 and 118 after. The program beside the page uses the 99, and they give the 0.03065 mg of the page.
- The two values outside the limits were "discarded and repeated". They are in the file.

## Uncertainty

A single value scatters by 0.031 mg from one calibration to the next. Neighbours in time are more alike than independent values: also before 1985 there are two rows of nine values on one side of the middle.

# Citation

*NIST Interagency Report 8154*, National Institute of Standards and Technology, October 2016, <https://doi.org/10.6028/NIST.IR.8154>, Table 2, page 9. It reports an exercise in which laboratories measured nutrients in samples that NIST sent to them.

## File

`extract/iodine.csv` has the mass fraction of iodine in mg/kg in two materials: tablets with vitamins and minerals (SRM 3280) and dry cat food (SRM 3290). A row is one laboratory, known by a number only. `a`, `b` and `c` are its results, then come the mean and the standard deviation that the report prints. `nan` is an empty cell.

NIST certifies 130.9 ± 6.5 mg/kg for the tablets. For the cat food it gives 3.23 ± 0.52 mg/kg as a reference value, which is one step below a certified value (page 6). The number after ± is an interval of 95 percent. Table 2 prints 131 ± 13 and 3.23 ± 1.03. These are the target ranges of the exercise, and they are twice as wide as the interval (page 5).

## Two typings

A program took the numbers from the text layer of the file. They were typed a second time from the picture of the page, and `typed-again/` has this second typing. The program and the reader of the picture did not see each other's numbers. All numbers are the same. No person has compared the table with the page yet.

## Uncertainty

- Within one laboratory the results scatter by 1 to 16 percent (one standard deviation). Between the laboratories they scatter much more.
- One laboratory found 30.5 mg/kg in the cat food, near ten times the value of NIST, and one found 0.70. The report gives no reason. Both stay in the extract.
- The report gives a robust mean and a robust standard deviation: 131 and 20 mg/kg for the tablets, 3.52 and 0.70 for the cat food. It counts 10 and 11 laboratories. The table has 11 and 12 rows; the row of L152 has one value and no standard deviation.
- For L137 and the tablets the three printed values have the mean 204.3, and the report prints 205.

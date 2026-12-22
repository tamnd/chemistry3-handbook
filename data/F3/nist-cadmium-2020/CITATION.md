# Citation

*NIST Interagency Report 8308*, National Institute of Standards and Technology, 2020, <https://doi.org/10.6028/NIST.IR.8308>, Table 2-2, page 36. It reports an exercise in which laboratories measured nutrients and toxic elements in samples that NIST sent to them.

## File

`extract/cadmium.csv` has the mass fraction of cadmium in mg/kg in chocolate and in peanut butter. A row is one laboratory, known by a number only. `a`, `b` and `c` are its results, then come the mean and the standard deviation that the report prints. `nan` is an empty cell. A cell such as `<0.010` is kept as it is printed: the laboratory could not see so little.

NIST gives 0.0734 ± 0.0077 mg/kg for the chocolate and 0.0559 ± 0.00086 mg/kg for the peanut butter.

## Two typings

A program took the numbers from the text layer of the file. They were typed a second time from the picture of the page, and `typed-again/` has this second typing. The program and the reader of the picture did not see each other's numbers. All cells are the same. No person has compared the table with the page yet.

## Uncertainty

- The report gives a robust mean over the laboratories: 0.0702 mg/kg with an uncertainty of 0.0013 for the chocolate, and 0.0540 with 0.0011 for the peanut butter.
- D019 is marked in the report as a possible outlier in both materials. Its results stay in the extract.
- D036 reports `<0.000` for the peanut butter, which is no useful limit. It stays as it is printed.
- Some laboratories give two decimals and some four. A standard deviation of 0.0000 means that the three rounded values are equal, and not that the work has no scatter.

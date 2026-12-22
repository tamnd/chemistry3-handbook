# Citation

A. Possolo, *Simple Guide for Evaluating and Expressing the Uncertainty of NIST Measurement Results*, NIST Technical Note 1900, 2015, <https://doi.org/10.6028/NIST.TN.1900>, example E31, Exhibit 45, page 85. The book reference is `possolo2015`.

NIST gives the origin: the samples of A. Lucas and co-authors, *Journal of Dairy Research* 54, 487 (1987), <https://doi.org/10.1017/S0022029900025693>, as J. M. Bland and D. G. Altman print them in *Statistical Methods in Medical Research* 8, 135 (1999), Table 3. These two papers were not read for this folder.

## File

`extract/milk.csv` has 45 samples of human milk. Each was analysed by two methods, and both results are the mass of fat in g per 100 mL.

- `glycerol_g_per_100mL`: an enzyme splits the fat, and the glycerol that comes out is measured.
- `gerber_g_per_100mL`: the method of Gerber, which reads the height of the fat in a narrow glass.

The number of a sample counts down the columns of the exhibit. It is not a number of the source.

## Two typings

A program took the numbers from the text layer of the file. They were typed a second time from the picture of the page, and `typed-again/` has this second typing. The program and the reader of the picture did not see each other's numbers. All numbers are the same. No person has compared the table with the page yet.

## Uncertainty

- The source gives no uncertainty for one result. The results have two decimals.
- The two methods differ by 0.00 g per 100 mL in the mean. NIST draws limits at two standard deviations of the difference, 0.17 on each side.
- NIST notes that the difference changes along the scale: the first method tends to be higher where there is little fat and lower where there is much.

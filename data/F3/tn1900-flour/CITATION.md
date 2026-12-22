# Citation

A. Possolo, *Simple Guide for Evaluating and Expressing the Uncertainty of NIST Measurement Results*, NIST Technical Note 1900, 2015, <https://doi.org/10.6028/NIST.TN.1900>, example E22, page 70. The book reference is `possolo2015`.

NIST took the numbers from Analytical Methods Committee, "Robust statistics: how not to reject outliers. Part 1", *Analyst* 114, 1693 (1989), <https://doi.org/10.1039/AN9891401693>. That paper was not read for this folder.

## File

`extract/flour.csv` has 24 results for the mass fraction of copper in wholemeal flour, in µg/g, in the order in which NIST prints them. They were found under conditions of repeatability: one method, one place, a short time.

## Two typings

A program took the numbers from the text layer of the file. They were typed a second time from the picture of the page, and `typed-again/` has this second typing. The program and the reader of the picture did not see each other's numbers. All numbers are the same. No person has compared the table with the page yet.

## Uncertainty

- The source gives no uncertainty for one result. 22 of the 24 lie between 2.2 and 3.8 µg/g.
- One result is 28.95 µg/g. It lifts the mean to 4.28 µg/g, which is above all results but two. The median is 3.39 µg/g, and the method of Huber gives 3.21 with a standard uncertainty of 0.14 µg/g.
- Nobody knows today what happened to the sample with 28.95. The extract keeps it.

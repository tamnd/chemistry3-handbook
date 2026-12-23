# Citation

- NIST/SEMATECH, "e-Handbook of Statistical Methods", Section 4.6.1, "Load Cell Calibration", <https://www.itl.nist.gov/div898/handbook/pmd/section6/pmd61.htm>, doi:10.18434/M32189. The reference of the book is `nistloadcell2012`.

## Files

| File | Source | What it holds |
| --- | --- | --- |
| `extract/points.csv` | the table of Section 4.6.1.1 | forty points: the set, the load in units, and the deflection of the cell |

The page gives twenty loads from 150,000 to 3,000,000 units, measured twice, each time in the order of rising load. It does not say which unit the load has, and it gives no unit for the deflection. So the book writes "units". The column `set` is ours. It follows from the order of the rows and from the sentence on the page that the data were taken in two sets.

## Check

A program took the points from the page. `fetch.py` compares them with the page again. It also computes the line and the curve with a square, and it compares them with the numbers of Sections 4.6.1.3 and 4.6.1.7. The same forty points are the set "Pontius" of the Statistical Reference Datasets of the same institute, and its certified numbers agree with ours to eight digits.

## Uncertainty

The page gives no uncertainty for a load. The scatter of the deflection follows from the two sets: the same load gave two readings that differ, and the scatter of one reading is 0.00021.

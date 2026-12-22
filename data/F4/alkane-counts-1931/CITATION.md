# Citation

The numbers of alkanes, as two papers print them. Read on 2026-12-23 in the scans of the On-Line Encyclopedia of Integer Sequences.

- A. Cayley, *Berichte der deutschen chemischen Gesellschaft* 8, 1056 to 1059 (1875), doi:10.1002/cber.18750080252, reference `cayley1875`. The table is on page 1058, in the row "Summe". Scan: https://oeis.org/A000022/a000022.pdf
- H. R. Henze and C. M. Blair, *Journal of the American Chemical Society* 53, 3077 to 3085 (1931), doi:10.1021/ja01359a034, reference `henze1931`. The numbers are in Table II on page 3084. Scan: https://oeis.org/A000601/a000601_1.pdf

## File

`extract/printed.csv` has one row for each number of carbons.

| Column | What it holds |
| --- | --- |
| `carbons` | the number of carbons of the alkane |
| `cayley_1875` | the total that Cayley prints; he stops at 13 |
| `henze_blair_1931` | the total that Henze and Blair print, for 1 to 20, 25, 30 and 40 carbons |

The numbers are as printed, with the errors. Four of them are wrong: 357 (right: 355) and 799 (802) in 1875, 147,284 for 19 carbons (148,284) and 62,491,178,805,831 for 40 carbons (62,481,801,147,341) in 1931. In our scan somebody has crossed out the number for 19 carbons by hand and written the right one beside it. The printed one can still be read.

## Two typings

`typed-again/` is a second typing from the scans. The two are the same. Both were made by programs, and no person has compared the table with the pages yet.

`fetch.py` counts the alkanes again in its own way and compares. All other numbers agree with the count. With a folder as its argument it also gets the list A000602 of the encyclopedia and compares it with the count for 1 to 60 carbons. They agree.

## Uncertainty

- A count has no error of measurement. A number is right or wrong.
- The count is one of constitutions: which atom is joined to which. Mirror images are not counted as two, and nobody asks if there is room for the atoms.
- We do not know if the wrong digit for 19 carbons comes from the authors or from the printer.

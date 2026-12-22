# Citation

W. J. Youden, *Experimentation and Measurement*, NBS Special Publication 672, U.S. Department of Commerce, 1984, <https://doi.org/10.6028/NBS.SP.672>. The first print is of 1962. The book reference is `youden1984`.

## Files

| File | Source | What it holds |
| --- | --- | --- |
| `extract/paper.csv` | Table 2, page 31 | 24 students each measured the thickness of the paper of a book four times, in mm for one sheet |
| `extract/rod.csv` | Table 6, page 42 | the magnesium in percent at 50 spots of a rod of an alloy, each analysed two times. All first results were made before the second ones |
| `extract/sun.csv` | Table 16, page 94 | 15 values of the mean distance from the earth to the sun, 1895 to 1961, in millions of miles, with the limits that each author gave |

The rod was about 100 m long and was cut into 100 bars. Five bars were taken, and each had the same ten spots. "Position" is the number of the spot in Figure 3 of the source.

## Two typings

A program took the numbers from the text layer of the file. They were typed a second time from the picture of the page, and `typed-again/` has this second typing. The program and the reader of the picture did not see each other's numbers. One name is spelled with other spaces, and all numbers are the same. No person has compared the table with the page yet.

## Uncertainty

- The paper: a stack was measured in millimetres and divided by the number of sheets, so the last two digits are not certain. The last reading of student U, 0.0466 mm, is little more than half of the others. Youden takes it as a mistake and leaves it out of his mean. It stays in the extract.
- The rod: the results have three decimals. The 100 results scatter by 0.0030 percent (one standard deviation). The first 50 have a higher mean than the second 50, 0.06886 against 0.06666 percent, so the scatter is not all chance.
- The rod: Youden counts 40 pairs with a higher first result and 10 with a lower one. The table has 38, 8, and 4 pairs that are equal; he gives half of the equal pairs to each side.
- The sun: the limits are those of the authors. They do not all mean the same thing, and later values lie outside many of them.

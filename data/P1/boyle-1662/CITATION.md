# Citation

Robert Boyle, *A Defence of the Doctrine Touching the Spring and Weight of the Air*, London 1662, page 60, "A Table of the Condensation of the Air".

The book reference is `boyle1662` in `refs/boyle1662.yaml`. Two copies were read, both as pictures of the page on the Internet Archive:

- the first copy, leaf n73 of <https://archive.org/details/bim_early-english-books-1641-1700_a-defence-of-the-doctrin_boyle-robert_1662>;
- the second copy, leaf n304 of <https://archive.org/details/bim_early-english-books-1641-1700_new-experiments-physico-_boyle-robert_1662>, where the *Defence* is bound behind another book.

## What was measured

Air was shut into the short leg of a bent glass tube. Mercury was poured into the long leg, and the air took less and less room. Pages 58 to 61 tell how.

This is a data set to analyse. Do not do the experiment: mercury and its vapour are toxic.

## Files

| File | What it holds |
| --- | --- |
| `extract/condensation.csv` | The 25 rows as they are printed. A1: the room of the air, in spaces of a quarter of an inch. A2: the same in inches. B: the height of the mercury in the long leg over that in the short one, in inches. D: B with the pressure of the outside air, 29 1/8 inches. E: what D should be if pressure times room keeps its value |
| `extract/pressure-volume.csv` | Computed by `fetch.py` from A1 and D: the room, the pressure in inches of mercury and in kPa, and their product |

One inch of mercury at 0 °C is 3.386 kPa. Boyle does not give the temperature of his mercury. At 20 °C it would be 0.4 percent less.

## Two typings

The table was typed two times from the picture of the first copy. The second typist did not see the first typing. Both were programs that read images. No person has compared the table with the book yet. Of 125 cells, 121 were the same. The other four were settled with the second copy:

- Row 15, D: one typing had 93 1/16 and the other 93 2/16. The numerator is full of ink. The second copy has the narrow shape of a 1, and the sum also asks for 1/16.
- Row 13, E: one typing had 107 7/13 and the other 107 7/15. The second copy has 13.
- Row 23, B: the 6 of 3/16 is not printed, in both copies.
- Row 16, B: 58, and then a 2 over the 6 of 16 with nothing over the 1, in both copies. `58 2/16` is what the ink says. See below.

So `typed-again/` has the second typing with these four cells settled.

## Uncertainty

- Boyle gives no error. The heights are in sixteenths of an inch, and the room in quarters of an inch.
- The product of room and pressure has the mean 1408.0 and a scatter of 0.35 percent (one standard deviation). An error of 0.01 inch in a column of air of 3 inches is already 0.3 percent.
- The temperature is not given. A change of 1 °C moves the product by 0.3 percent.

## Misprints and misfits

The extract has the numbers as they are printed.

- Row 16: B + C is 87 4/16, and D is 87 14/16. With B = 58 12/16 the sum fits. The 2 stands in the place of the second digit of a numerator, so a 1 before it was lost in the press. This is our reading.
- Row 17: B + C is 82 13/16, and D is 82 12/16.
- Row 36: the numerator of D is missing in the second copy. The first copy has a small 4 with no bar under it. The sum gives 4/16.
- Row 42: E is 33 1/7. The rule gives 33 2/7.

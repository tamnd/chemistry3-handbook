# Citation

*Polarimetry*, Circular of the Bureau of Standards No. 44, first edition, Washington, 15 January 1914, Table 19, pages 127 and 128, <https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular44.pdf>. The book reference is `nbs1914`. The circular takes the numbers from F. Plato, Kaiserliche Normal-Eichungs-Kommission, Wissenschaftliche Abhandlungen 2, page 153, 1900. We did not read this paper.

## Files

| File | What it holds |
| --- | --- |
| `extract/densities.csv` | the density in g/mL of a solution of cane sugar in water at 20 °C, for 0 to 65 grams of sugar in 100 g of solution |

The table of the source has a row for each percent from 0 to 100 and a column for each tenth. We took each fifth row and the first column.

## Two typings

The numbers were typed from the picture of the page, and `typed-again/` has this typing. The text layer of the file is a second reading of the page, made by another program, and `extract/` has the rows as they stand there. The two agree. For seven rows `fetch.py` also compares the mass of a gallon with Table 1 of Circular 375 of the Bureau (1929, book reference `snyder1929`). That table is computed from the same measurements, so it tests the typing and not the measurements. No person has compared the table with the page yet.

## Uncertainty

- The source gives six decimals and no uncertainty. It says that the table is the basis for the hydrometers of the Bureau.
- A test that we can make: the room that one gram of sugar takes in the water grows without a jump, from 0.6156 to 0.6293 mL. An error of 0.0001 in one density would show.
- The litre of 1914 was 1.000028 dm³. This changes the density in the fifth decimal, far below what the lab needs.

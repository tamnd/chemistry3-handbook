# Citation

Seven records of the Crystallography Open Database, <https://www.crystallography.net/cod/>, read on 2026-12-28. Each record names the paper that it comes from. Cite the paper and the record together. We read the records and not the papers.

| Record | Crystal | Paper |
| --- | --- | --- |
| [9016385](https://www.crystallography.net/cod/9016385.html) | forsterite, Mg2SiO4, synthetic | K. Fujino and co-workers, Acta Crystallographica B 37, 1981, pages 513 to 518 |
| [9000166](https://www.crystallography.net/cod/9000166.html) | olivine with 10 percent iron | J. D. Birle and co-workers, American Mineralogist 53, 1968, pages 807 to 824 |
| [9000315](https://www.crystallography.net/cod/9000315.html) | olivine with 29 percent iron, at 24 degrees Celsius | G. E. Brown and C. T. Prewitt, American Mineralogist 58, 1973, pages 577 to 587 |
| [9000167](https://www.crystallography.net/cod/9000167.html) | olivine with 46 percent iron and a little manganese and calcium | J. D. Birle and co-workers, American Mineralogist 53, 1968, pages 807 to 824 |
| [1000064](https://www.crystallography.net/cod/1000064.html) | fayalite, Fe2SiO4, synthetic | K. Fujino and co-workers, Acta Crystallographica B 37, 1981, pages 513 to 518 |
| [9000435](https://www.crystallography.net/cod/9000435.html) | pyrope, Mg3Al2Si3O12, at 25 degrees Celsius | E. P. Meagher, American Mineralogist 60, 1975, pages 218 to 228 |
| [9000439](https://www.crystallography.net/cod/9000439.html) | grossular, Ca3Al2Si3O12, at 25 degrees Celsius | E. P. Meagher, American Mineralogist 60, 1975, pages 218 to 228 |

The book references are `cod` and the number of the record, as in `refs/cod9000166.yaml`.

## What was measured

The authors of the papers measured the edges of the cells and the places of the atoms with X-rays. We computed the distances from them.

## Files

| File | What it holds |
| --- | --- |
| `extract/cells.csv` | the three edges in pm and the volume of the cell in cubic nanometres. A cell of olivine has 4 formula units, one of garnet has 8 |
| `extract/seats.csv` | for each kind of seat the number of oxygen neighbours, the shortest, the longest and the mean distance, and the distance of the next oxygen. In olivine M1 and M2 are the two seats with six neighbours, T is the seat of silicon. In garnet X has eight neighbours, Y has six and T four |
| `extract/places.csv` | the places of the atoms in the olivine with 10 percent iron, as parts of the edges, for the drawings. The space group is written as P b n m |

The column `iron_percent` is the share of iron in the seats M, from the formula of the record.

## Uncertainty

- The records of 1968, 1973 and 1975 give no error. Fujino and co-workers give errors of the places in the fourth and fifth decimal place, which is less than 0.1 pm in a distance.
- The five olivines come from three papers with different instruments. The distance from silicon to oxygen differs by 0.4 pm between them, without an order, and this is a fair measure of how far the papers agree.
- The mean distance hides that a seat is not regular. In M2 the longest distance is 16 to 23 pm longer than the shortest.

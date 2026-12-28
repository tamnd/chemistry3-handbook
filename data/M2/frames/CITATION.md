# Citation

Eight records of the Crystallography Open Database, <https://www.crystallography.net/cod/>, read on 2026-12-28. Each record names the paper that it comes from. Cite the paper and the record together.

| Record | Solid | Paper |
| --- | --- | --- |
| [1010031](https://www.crystallography.net/cod/1010031.html) | rhenium trioxide | K. Meisel, Zeitschrift für anorganische und allgemeine Chemie 207, 1932, pages 121 to 128 |
| [9006864](https://www.crystallography.net/cod/9006864.html) | strontium titanate | R. H. Mitchell, A. R. Chakhmouradian and P. M. Woodward, Physics and Chemistry of Minerals 27, 2000, pages 583 to 589 |
| [1567488](https://www.crystallography.net/cod/1567488.html) | calcium titanate | R. Ali and M. Yashima, Journal of Solid State Chemistry 178, 2005, pages 2867 to 2872 |
| [1513252](https://www.crystallography.net/cod/1513252.html) | barium titanate, first record | N. Yasuda and co-workers, Journal of Synchrotron Radiation 16, 2009, pages 352 to 357 |
| [2100858](https://www.crystallography.net/cod/2100858.html) | barium titanate, second record | R. H. Buttner and E. N. Maslen, Acta Crystallographica B 48, 1992, pages 764 to 769 |
| [9002044](https://www.crystallography.net/cod/9002044.html) | spinel | S. A. T. Redfern, R. J. Harrison, H. St. C. O'Neill and D. R. R. Wood, American Mineralogist 84, 1999, pages 299 to 310 |
| [9000926](https://www.crystallography.net/cod/9000926.html) | magnetite | B. A. Wechsler, D. H. Lindsley and C. T. Prewitt, American Mineralogist 69, 1984, pages 754 to 770 |
| [1543900](https://www.crystallography.net/cod/1543900.html) | magnesium chromite | S. C. Tarantino and co-workers, IUCrJ 3, 2016, pages 354 to 366 |

The oxygen parameters of ten spinels are from Table 1 of H. St. C. O'Neill and A. Navrotsky, American Mineralogist 68, 1983, pages 181 to 194, <http://www.minsocam.org/ammin/AM68/AM68_181.pdf>.

The cells of the four forms of barium titanate are from the page Barium titanate of Wikipedia, <https://en.wikipedia.org/wiki/Barium_titanate>. We did not open the papers that the page cites.

## What was measured

The authors of the papers measured the edges of the cells and the places of the atoms with X-rays or neutrons. We computed the distances, the angles and the densities from them.

## Files

| File | What it holds |
| --- | --- |
| `extract/cells.csv` | 8 crystals: the edges in pm, the number of formula units, the density, and the two angles at oxygen between two neighbouring small ions |
| `extract/distances.csv` | the distances in pm from a metal ion to its nearest oxygen ions |
| `extract/spinels.csv` | 10 spinels: the oxygen parameter `u`, counted from the corner of the cell where the centre of a small place lies, and the order |
| `extract/barium-titanate.csv` | 4 forms: the temperature in kelvin, the edges and the angle |

`fetch.py` loads the records and computes the first two files. The other two were typed from their sources.

## Uncertainty

- The two records of barium titanate differ by 12 pm in the shortest distance from titanium to oxygen. The first gives the place of titanium with an error of 0.005 of the edge, which is 2 pm, and those of the oxide ions with an error of 0.013, which is 5 pm.
- The record 2100858 lists no symmetry operations. `fetch.py` has the eight operations of its group, P 4 m m.
- The paper of 1983 prints the formula MgFe2O4 in two rows of its table with different values and orders, so it is left out here. It prints MgV2O4 a second time among the spinels with a charge of 4, where the formula must be a slip. The row among the spinels with charges 2 and 3 is used.
- In that table normal means that less than two thirds of a small place are held by the ion with charge 3, and inverse means more.

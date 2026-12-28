# Citation

- H. E. Swanson, M. I. Cook, T. Isaacs and E. H. Evans, *Standard X-ray Diffraction Powder Patterns*, National Bureau of Standards Circular 539, volume 9, 1960, page 3: alumina, doi:10.6028/NBS.CIRC.539v9. The reference of the book is `swanson1960`.
- The same series, volume II, 1953, page 52, calcite (`swanson1953`, doi:10.6028/NBS.CIRC.539v2); volume III, 1954, pages 25 and 54, quartz and aragonite (`swanson1954`, doi:10.6028/NBS.CIRC.539v3); volume V, 1955, pages 22 and 23, chromium oxide (`swanson1955a`, doi:10.6028/NBS.CIRC.539v5); volume 6, 1956, page 31, magnesium hydroxide (`swanson1956`, doi:10.6028/NBS.CIRC.539v6).
- *X-ray Data Booklet*, Lawrence Berkeley National Laboratory, Table 1-2 (`xraybooklet2026`), https://xdb.lbl.gov/Section1/Table_1-2.pdf.
- X-ray Transition Energies Database, NIST (`nistxray2026`), for the second value of aluminium.
- V. G. Tsirelson and co-workers, *physica status solidi (a)* 87, 1985, 425 to 433, through record 1000017 of the Crystallography Open Database (`cod1000017`), https://www.crystallography.net/cod/1000017.html.

## Files

| File | Source | What it holds |
| --- | --- | --- |
| `extract/lines.csv` | the columns of the Bureau in the tables of the circular | distance in ångström and strength of the first lines, where the strongest line of a solid is 100 and "<1" stands as 0 |
| `extract/cells.csv` | the same pages | the edges of the cell in ångström, the angle between a and b, the formulas in one cell, the molar mass from today's atomic masses |
| `extract/corundum-atoms.csv` | record 1000017 | one place of aluminium and one of oxygen; the symmetry of the crystal gives the others |
| `extract/x-ray-lines.csv` | Table 1-2, column of the line K alpha 1 | energy in electronvolts for sixteen elements |

All lines were measured with copper rays of 1.5405 Å. The page of aragonite gives no numbers of planes for two lines, 2.700 and 2.409 Å; we wrote 012 and 031, which follow from the cell. For the line 2.188 the page prints 040; the cell gives 1.992 Å for these planes and 2.189 Å for 211, so we wrote 211. The cell of chromium oxide was typed without a picture of its page; the density that follows from it, 5.245 g/cm³, is the one that the page prints. The cell of chromium oxide was typed without a picture of its page; the density that follows from it, 5.245 g/cm³, is the one that the page prints. For magnesium hydroxide we took no cell from the page: `fetch.py` computes it from two of the lines.

## Two typings

The lines were typed twice from pictures of the pages on 2026-12-28, and the two lists are the same. One reader did both, and this reader is a program. No person has compared the table with the pages yet. As a further check `fetch.py` computes each distance from the cell. The energies of the elements were typed once and are checked against Moseley's rule.

## Uncertainty

The distances have three digits after the point down to about 1.24 Å and four below; a few have two. They agree with the cell to 0.25 percent or better. The strengths are heights above the background and are good for "strong" and "weak": between two patterns of one solid in the same circular they differ by large factors, because flat or long grains lie down in the holder. The energies of the lines are good to better than 1 eV from sodium on. The lines of carbon, nitrogen and oxygen move by about 1 eV with the compound.

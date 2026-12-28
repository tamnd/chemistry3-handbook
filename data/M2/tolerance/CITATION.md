# Citation

C. J. Bartel, C. Sutton, B. R. Goldsmith, R. Ouyang, C. B. Musgrave, L. M. Ghiringhelli and M. Scheffler, New tolerance factor to predict the stability of perovskite oxides and halides, Science Advances 5, 2019, eaav0693, <https://doi.org/10.1126/sciadv.aav0693>. The preprint is arXiv 1801.07700.

The table is the file `TableS1.csv` of <https://github.com/CJBartel/perovskite-stability>, read on 2026-12-28.

## What was measured

Others had made each of the 576 solids and found its structure. The authors of the paper collected the results from the literature. The radii are the ones of R. D. Shannon, Acta Crystallographica A32, 1976, pages 751 to 767, and some that the authors worked out from the lengths of bonds.

## Files

| File | What it holds |
| --- | --- |
| `extract/solids.csv` | 576 solids ABX3: the elements, the charges, the three radii in pm, whether the solid is a perovskite, and the number tau of the paper |

`fetch.py --check` computes the tolerance factor of all solids and counts how often two limits are right.

## Uncertainty

- The word perovskite means here a frame of octahedra that share corners. It does not mean that the solid is a cube.
- The table gives one structure for each formula. It is the one that was found, and for some solids only high pressure gives it.
- For magnesium the table has the radius with eight neighbours, since the table of Shannon has none with twelve.
- The limits of the paper were chosen with a part of the same solids.

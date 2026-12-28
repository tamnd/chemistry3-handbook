# Citation

Fifteen records of the Crystallography Open Database, <https://www.crystallography.net/cod/>, read on 2026-12-28. Each record names the paper that it comes from. Cite the paper and the record together.

| Record | Solid | Paper |
| --- | --- | --- |
| [4121514](https://www.crystallography.net/cod/4121514.html) | lithium oxide | W. I. F. David and co-workers, Journal of the American Chemical Society 129, 2007, pages 1594 to 1601 |
| [9008671](https://www.crystallography.net/cod/9008671.html) | magnesium oxide | R. W. G. Wyckoff, Crystal Structures, volume 1, 1963, pages 85 to 237 |
| [9008605](https://www.crystallography.net/cod/9008605.html) | calcium oxide | R. W. G. Wyckoff, Crystal Structures, volume 1, 1963, pages 85 to 237 |
| [9004141](https://www.crystallography.net/cod/9004141.html) | rutile | E. P. Meagher and G. A. Lager, The Canadian Mineralogist 17, 1979, pages 77 to 85, at 25 degrees Celsius |
| [9007457](https://www.crystallography.net/cod/9007457.html) | sodium fluoride | V. T. Deshpande, Acta Crystallographica 14, 1961, page 794 |
| [9008652](https://www.crystallography.net/cod/9008652.html) | potassium fluoride | R. W. G. Wyckoff, Crystal Structures, volume 1, 1963, pages 85 to 237 |
| [2300449](https://www.crystallography.net/cod/2300449.html) | fluorite | M. Schreyer, L. Guo and S. Thirunahari, Journal of Applied Crystallography 47, 2014, pages 659 to 667 |
| [9003308](https://www.crystallography.net/cod/9003308.html) | sodium chloride | D. Walker and co-workers, American Mineralogist 89, 2004, pages 204 to 210 |
| [9003112](https://www.crystallography.net/cod/9003112.html) | potassium chloride | D. Walker and co-workers, American Mineralogist 89, 2004, pages 204 to 210 |
| [9008654](https://www.crystallography.net/cod/9008654.html) | potassium iodide | R. W. G. Wyckoff, Crystal Structures, volume 1, 1963, pages 85 to 237 |
| [9000107](https://www.crystallography.net/cod/9000107.html) | sphalerite | B. J. Skinner, American Mineralogist 46, 1961, pages 1399 to 1411 |
| [9008862](https://www.crystallography.net/cod/9008862.html) | cadmium sulfide | R. W. G. Wyckoff, Crystal Structures, volume 1, 1963, pages 85 to 237 |
| [9008596](https://www.crystallography.net/cod/9008596.html) | silver bromide | R. W. G. Wyckoff, Crystal Structures, volume 1, 1963, pages 85 to 237 |
| [1529745](https://www.crystallography.net/cod/1529745.html) | silver iodide | R. J. Cava, F. Reidinger and B. J. Wuensch, Solid State Communications 24, 1977, pages 411 to 416 |
| [9009138](https://www.crystallography.net/cod/9009138.html) | cadmium iodide | R. W. G. Wyckoff, Crystal Structures, volume 1, 1963, pages 239 to 444 |

The book references are `cod` and the number of the record, as in `refs/cod9003308.yaml`.

The radii are from R. D. Shannon, Acta Crystallographica A32, 1976, pages 751 to 767, <https://doi.org/10.1107/S0567739476001551>. We did not read the paper. We read two copies of its table:

- the file `periodic_table.json` of pymatgen, version 2023.9.10, <https://github.com/materialsproject/pymatgen>;
- the file `compiled_shannon.csv` of <https://github.com/ccoverstreet/Shannon-Ionic-Radii-Compiled>.

A script compared the two on 2026-12-28. All 484 values that stand in both are equal.

## What was measured

The authors of the papers measured the edges of the cells and the places of the atoms with X-rays or neutrons. We computed the distances from them. A radius was not measured. Shannon divided many measured distances into two parts, with an agreed size for oxide or fluoride.

## Files

| File | What it holds |
| --- | --- |
| `extract/distances.csv` | 15 crystals: the metal, its charge, the other element, the number of neighbours of the metal (`neighbours`) and of the other atom (`back`), and the shortest, the longest and the mean distance in pm |
| `extract/radii.csv` | 92 effective ionic radii in pm for 22 ions, with the charge and the number of neighbours |

`fetch.py` loads the records and computes `distances.csv`. The file `radii.csv` was taken from the two copies.

## Uncertainty

- Most records give no error. The distances are given to 0.1 pm, as computed from the edges.
- For sulfide, chloride, bromide and iodide the table of Shannon has one radius only, for six neighbours. It is used here also for crystals in which these ions have four or three neighbours.
- The table marks the radii of silver with four and six neighbours as computed from a rule for bond lengths, and not as an average of many crystals.

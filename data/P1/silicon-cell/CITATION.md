# Citation

Y. Azuma, P. Barat, G. Bartl, H. Bettin and 25 other authors, "Improved measurement results for the Avogadro constant using a 28Si-enriched crystal", *Metrologia* **52**, 360 (2015). doi:[10.1088/0026-1394/52/2/360](https://doi.org/10.1088/0026-1394/52/2/360). The numbers were read in the preprint, arXiv:1512.05642. The book reference is `azuma2015`.

B. Andreas and co-authors, "An accurate determination of the Avogadro constant by counting the atoms in a 28Si crystal", *Physical Review Letters* **106**, 030801 (2011). doi:[10.1103/PhysRevLett.106.030801](https://doi.org/10.1103/PhysRevLett.106.030801). Only the abstract was read, arXiv:1010.2317. The book reference is `andreas2011`.

The recommended values of CODATA of 1998, 2002, 2006, 2010, 2014, 2018 and 2022, on the pages of NIST, <https://physics.nist.gov/cuu/Constants/>. The book reference is `codata2022`.

## What the numbers are

Two balls of silicon of about 1 kg each were cut from one crystal in which nearly all atoms are silicon-28. The mass, the volume, the edge of the unit cell and the molar mass were measured. With eight atoms in each cell they give the number of atoms in one mole.

## Files

`fetch.py` reads all files from the sources, so nobody typed them.

| File | What it holds |
| --- | --- |
| `extract/two-spheres.csv` | Table 12 of the paper of 2015: M, a, V, m, density and N_A of the balls AVO28-S5c and AVO28-S8c, each with its standard uncertainty. The values are for the silicon without the thin oxide on it, at 20 degrees C and in vacuum |
| `extract/budget-s5c.csv` | Table 13: the parts of the uncertainty of N_A for the first ball, in parts per thousand million |
| `extract/values.csv` | N_A in units of 1e23 per mole from 1998 to 2018: the recommended values of CODATA, and the two results from silicon-28. From 2018 on the number is exact |
| `extract/codata-2022.csv` | The edge of the cell of natural silicon and its molar volume, CODATA 2022 |

## Uncertainty

- All uncertainties are standard uncertainties. About two results in three lie within one of them.
- The two balls came from one crystal and shared one measurement of the cell. So their results are not independent, and the mean has nearly the same uncertainty as each ball: 6.022 140 76(12).
- The result of 2011 rests on the same crystal. The authors say in 2015 that new mass standards change a later value of the same work by about 3 parts in 100 million, so the older value here is not corrected.
- The molar volume of CODATA 2022 is not independent of N_A. `fetch.py --check` shows that it is the exact N_A times one eighth of the volume of the cell.

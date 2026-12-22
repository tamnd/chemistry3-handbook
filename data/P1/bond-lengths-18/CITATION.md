# Citation

R. D. Johnson III (editor), *NIST Computational Chemistry Comparison and Benchmark Database*, NIST Standard Reference Database 101, Release 22, 2022. doi:[10.18434/T47C7Z](https://doi.org/10.18434/T47C7Z). The pages of the experimental geometries, <https://cccbdb.nist.gov/>. The book reference is `nistgeometry2022`.

D. Herberth, T. F. Giesen and K. M. T. Yamada, "Accidental Interactions in the Torsional Spectrum of Singly Deuterated Hydrogen Peroxide HOOD", arXiv:[2105.09186](https://arxiv.org/abs/2105.09186) (2021). Table 5. The book reference is `herberth2021`.

## What the numbers are

The lengths of eighteen bonds between two heavy atoms, in seventeen small molecules in the gas. Each bond has the number of shared pairs that the chapter counts for it.

## Files

| File | What it holds |
| --- | --- |
| `extract/lengths.csv` | The formula, the name and the CAS number of the molecule; the two atoms of the bond; the number of shared pairs, as a mean over the good drawings; how many such bonds the molecule has; the length in picometres; the book reference; and the paper that the page of the database names |

The pages give the lengths in ångström, 1 Å = 100 pm. We changed the unit and rounded to 0.1 pm. The number of pairs is not from the pages. It is the count of Chapter 10, and `fetch.py --check` compares it with the formula of the chapter for each molecule but nitrogen dioxide, which has an odd electron. Its two drawings share three pairs between two bonds.

## Uncertainty

- The pages give no uncertainty for most of the lengths. The last printed digit is 0.1 pm or smaller.
- The lengths are not all of one type. Those of N₂, O₂ and CO are for the lowest point of the energy curve. Others are a mean over the vibration in the lowest state, or come from a fit to several forms of the molecule. For one molecule such lengths differ by some tenths of a picometre up to about one picometre.
- The length of the O-O bond in hydrogen peroxide is for the molecule at rest, and a part of its corrections is calculated. The page of the database has an older value, 147.5 pm, so here two sources differ by 2.3 pm. We took the younger one.
- Two lengths of the same couple with the same number of pairs, H₂CO and CO₂, differ by 4.3 pm. So the number of pairs does not fix the length.

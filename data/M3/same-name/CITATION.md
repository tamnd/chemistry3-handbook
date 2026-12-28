# Citation

- B. Schuster, E. Cazares, E. Tarin and O. Wodo, "FAIR Train: tensile testing data", Zenodo, dataset (2026). doi:[10.5281/zenodo.23424130](https://doi.org/10.5281/zenodo.23424130). Book reference `schuster2026`.
- H. J. Grover, S. M. Bishop and L. R. Jackson, "Fatigue strengths of aircraft materials", NACA TN 2324 (1951), the table of the static tests. [NTRS 19930083007](https://ntrs.nasa.gov/citations/19930083007). Book reference `grover1951`.
- R. W. Smith, M. H. Hirschberg and S. S. Manson, "Fatigue behavior of materials under strain cycling in low and intermediate life range", NASA TN D-1574 (1963), Tables I and II. [NTRS 19630004374](https://ntrs.nasa.gov/citations/19630004374). Book reference `smith1963`.

## What was measured

Each pair has one name and two values. The bars of the class of 2025 are two flat bars with the same name; the source does not say how they were treated. The sheet of 1951 was pulled along the direction of rolling and across it. The bars of 1963 come from one melt of each steel. The two sets of steel 4130 were heated and cooled in two ways, and the two sets of steel 304 ELC are annealed and cold drawn. Each value of 1963 is the mean of three tests.

## Files

| File | Column | What it holds |
| --- | --- | --- |
| `pairs.csv` | `quantity` | tensile strength, yield strength at 0.2 percent, or modulus |
| | `unit` | the unit of the source: ksi in the two reports, MPa or GPa in our evaluation |
| | `first`, `second` | the smaller and the larger value |
| | `first_is`, `second_is` | which bar or state each value belongs to |
| `two-histories.csv` | `yield_ksi`, `strength_ksi`, `modulus_mpsi` | the row "4130 soft" and the row "4130 hard" of Table II |

The numbers of the two reports were typed from the scanned pages. The numbers of the class were computed. `fetch.py FOLDER` computes the four pairs of strengths again from `data/M3/tensile-class-bars/extract`. `SHA256SUMS` has the checksums of the two scanned reports as we read them on 28 December 2026, and of the archive of the class, which is the one of `data/M3/tensile-class-bars`.

## Uncertainty

- The two reports give no error for a mean of three bars, and so we give none.
- The two moduli of pair 8 come from the slopes of two curves. The class has 277 and 157 GPa for the same bars. Steel does not differ like this from bar to bar: the pair shows a fault of the test and not of the metal.
- The conditions of the treatments are in Table I of the report of 1963. They are left out here, because the book does not need them.

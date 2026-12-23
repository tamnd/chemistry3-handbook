# Citation

R. D. Johnson III (editor), *NIST Computational Chemistry Comparison and Benchmark Database*, NIST Standard Reference Database 101, Release 22, 2022. doi:[10.18434/T47C7Z](https://doi.org/10.18434/T47C7Z). The page "List of experimental polarizabilities", <https://cccbdb.nist.gov/pollistx.asp>. The book reference is `cccbdbpolarizability2026`.

A. Kramida, Yu. Ralchenko, J. Reader and NIST ASD Team, *NIST Atomic Spectra Database*, version 5.12, 2024. doi:[10.18434/T4W30F](https://doi.org/10.18434/T4W30F). The first ionization energies of ten neutral atoms. The book reference is `kramida2024`.

## What the numbers are

The polarizability and the first ionization energy of ten atoms: hydrogen, five noble gases, three alkali metals and zinc.

## Files

| File | What it holds |
| --- | --- |
| `extract/atoms.csv` | The symbol, the name and the nuclear charge of the atom; the polarizability as a volume in cubic ångström, with the digits of the page; the short label by which the page names its source; the first ionization energy in electronvolt, rounded to 0.001 eV |

## Uncertainty

- The page gives no uncertainty for each polarizability.
- The page calls its list "experimental". The value of hydrogen, 0.667 Å³, is to all its digits the 9/2 cubic bohr of the theory. We take it for a value of the theory. The page does not say so.
- The labels are `1977Mil/Bed:1` for H, Li and K and `1997Oln/Can:59` for the other seven. We did not open these two collections.
- The ionization energies are known to better than 0.001 eV. The one of hydrogen is a value of the theory, and the database marks it by brackets.

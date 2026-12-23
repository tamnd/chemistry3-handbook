# Citation

- "A value", *Wikipedia*, <https://en.wikipedia.org/wiki/A_value>, read on 2026-12-23. The book reference is `wikipediaavalue2026` in `refs/wikipediaavalue2026.yaml`. The page names E. L. Eliel, S. H. Wilen and L. N. Mander, *Stereochemistry of Organic Compounds*, Wiley, 1994, and three older books. We did not open them.
- "Table of A-Values", handout of the course CHEM 330, University of British Columbia, <https://groups.chem.ubc.ca/chem330/A-values.pdf>, read on 2026-12-23. The book reference is `ubcavalues2012` in `refs/ubcavalues2012.yaml`.

## Files

`extract/a-values.csv` has the group, the table (`wikipedia` or `handout`) and the value in kcal/mol, for 14 groups. One kcal is 4.184 kJ. The value is the energy that one mole of rings needs when the group goes from the outward place to the upright one. `fetch.py` took the numbers from the texts, and nobody typed them.

## Which value the book uses

The first table, with one exception. For the isopropyl group it has 3.0 kcal/mol, far more than for the ethyl group. The handout has 2.2, and Chapter 5 of O1 takes this value. For the *tert*-butyl group the first table says "> 4", and the text below it says 4.9.

## Uncertainty

- Both tables put values together that were measured in different solvents and at different temperatures. They give no errors.
- The two tables differ by up to 0.3 kcal/mol for most of the groups, which is about 1 kJ/mol. For OH and NH₂ the handout has two values, and the one with a star is for solvents that make hydrogen bonds.
- For the methyl group a paper of 1976 has 7.30 ± 0.25 kJ/mol at 172 K (`booth1976`, abstract only). The tables have 7.1 and 7.5.
- For the *tert*-butyl group the rare chair is one molecule in about 3900. The page does not say how its number was found, and the handout has only "> 4.5".

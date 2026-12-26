# Citation

The page [Glycolysis](https://en.wikipedia.org/wiki/Glycolysis) of Wikipedia, read on 2026-12-25 (last edit of the page: 25 December 2026, 03:27), section "Free energy changes". The book reference is `wikipediaglycolysis2026`.

The page takes both tables from a textbook, R. H. Garrett and C. M. Grisham, *Biochemistry*, pages 582 to 584. We did not read the textbook.

## What was measured

The amounts of the substances of glycolysis in human red blood cells, in mmol/L, and equilibrium constants of the single reactions, from which the standard Gibbs energies follow. Many laboratories did this work over many years. The page does not name them one by one.

## Files

- `extract/concentrations.csv`: 15 substances and their concentrations in mmol/L. The name `phosphate` stands for all forms of free phosphate.
- `extract/steps.csv`: the ten steps with what goes in and what comes out; the standard Gibbs energy at pH 7 in kJ/mol; the value that the page computes for the cell; and how often the step runs for one glucose. The last column is ours.
- `extract/steps-2011.csv`: a second set of standard values. It is from Table 4 of X. Li, F. Wu, F. Qi and D. A. Beard, *Database* 2011, bar005, [10.1093/database/bar005](https://doi.org/10.1093/database/bar005), read on 2026-12-27 in the open copy PMC3077827. We used the column of the values under the conditions of a muscle cell: 310.15 K, pH 7, an ionic strength of 0.18 mol/L, 0.8 mmol/L of magnesium. The names of the rows are those of the paper, and its Table 1 says in which direction each reaction is written. The file says for each step what we did with the value. The reference is `li2011`.

Water and hydrogen ions are not in the quotient: the standard values hold for pH 7 and for water as the solvent. The numbers were typed by hand and then found again in the page by `fetch.py`.

## Uncertainty

- The page gives no doubt for any number. It says itself that some of the concentrations "are not accurately known", because a step that runs forward cannot have a Gibbs energy above zero, and four of the ten computed values lie a little above zero.
- The amount of 1,3-bisphosphoglycerate, 0.001 mmol/L, has one digit. A change by a factor of two moves steps 6 and 7 by 1.8 kJ/mol, in opposite directions.
- NAD⁺ and NADH are not in the table. The page says that their ratio is about 1000. We compute step 6 with this ratio.
- The standard values hold for 25 °C and are used here at 37 °C. They come from different laboratories and salts. For the whole path they add up to −74.0 kJ/mol. The second set, for 37 °C, adds up to −88.45 kJ/mol.
- The cell values computed again from the two tables agree with the column of the page within 0.2 kJ/mol.

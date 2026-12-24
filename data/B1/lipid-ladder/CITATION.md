# Citation

Ten permeabilities of one kind of lipid sheet, and how much of each substance goes into hexadecane. Anne Walter and John Gutknecht, "Permeability of small nonelectrolytes through lipid bilayer membranes", *The Journal of Membrane Biology* 90 (3), 207 to 217, 1986, [doi:10.1007/BF01870127](https://doi.org/10.1007/BF01870127), Table 1. The book reference is `walter1986`. We did not open the paper. We read its table as a picture on [BioNumbers, BNID 110816](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=110816) on 2026-12-24, reference `bionumberspermeability2026`.

## Files

- `extract/permeability.csv`: one row for each of ten substances, in the order of the molar mass. The columns are the name, the formula, the molar mass, the permeability in cm/s, and the partition coefficient between hexadecane and water.
- `fetch.py` checks the molar masses, the quotients and the counts of swaps that the chapter prints. With a folder it opens the page again and looks for the title of the paper.

## Uncertainty

- The numbers were typed by hand from a picture. No second person has compared them with it.
- Ten substances of 22 are a choice. We took small molecules that a reader knows from other chapters. With other ten the counts of swaps are different.
- The sheets are flat films of the lipids of egg yolk with some decane in them, at 25 °C. The paper gives its own errors, and we did not take them over. Other papers have values for water, urea and glycerol that differ by a factor of two to ten.
- The acids are in their form without a charge. In water at pH 7 only a small part of them has this form.
- The molar masses are our own sums from the formulas.

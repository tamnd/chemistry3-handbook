# Citation

J.-F. Doussin, A. Monod, "Structure-activity relationship for the estimation of OH-oxidation rate constants of carbonyl compounds in the aqueous phase", *Atmospheric Chemistry and Physics* 13, 11625 to 11641 (2013), https://doi.org/10.5194/acp-13-11625-2013. The book reference is `doussin2013`. The article was read on 2026-12-24.

## Files

- `extract/constants.csv`: from Table 1, pages 11627 to 11629, all rows of 14 of its substances. `k_hydration` is the amount of the hydrate divided by the amount of the form with C=O, both in water. `kind` is the comment of the table: experimental, review, computed, structure-activity (an estimate from a formula with groups), or no mark. The row "preferred" is the value that the authors chose.
- `extract/rates.csv`: from Table 2, page 11631, the rows of methanal and ethanal. `k_in_per_s` is the rate constant for taking up water and `k_out_per_s` the one for losing it. A 1 under `k_in_recalculated` or `k_out_recalculated` stands for the star of the table: this value was not measured. It was calculated from the other rate and from the preferred constant. A row with a star therefore says nothing about the constant.

## Two readings

`extract/` was cut out of the text of the PDF file by a program. `typed-again/` was typed from pictures of the same pages. The two are the same in each cell. The same agent, which is a program, made both, and no person has compared them with the pages yet.

## Uncertainty

- The article gives no error for a constant. The scatter of the values shows it: a factor of 1.6 for ethanal among the experimental values, a factor of 1.8 for methanal (one of them at 293 K), and a factor of 5 for butane-2,3-dione.
- Acetone has no value that the table marks as experimental. Its preferred value comes from a review of 1966.
- The preferred value of pyruvic acid (1.4) is the lowest value of the table, and the values with the mark "experimental" go from 1.55 to 2.26.
- The numbers were not compared with the older papers that the table names.

# Citation

I. Dostrovsky, E. D. Hughes, "Mechanism of substitution at a saturated carbon atom. Part XXVI. The rôle of steric hindrance", *Journal of the Chemical Society* 1946, 157 to 161, https://doi.org/10.1039/jr9460000157. The book reference is `dostrovsky1946`. The numbers come from the scan of the journal at the Internet Archive, read on 2026-12-23.

## Files

- `extract/bromides.csv`: Table I, page 159. Second-order constants of five primary bromides with sodium ethoxide in dry ethanol, at 55 °C and 95 °C.
- `extract/arrhenius.csv`: Table II of the same page, the two constants A and E of the Arrhenius equation. E is in kcal/mol, as in the paper.

## Two typings

`extract/` was typed from the page images. `typed-again/` was typed in a second reading of the same images. The two are the same in each cell. The same program made both, and it had seen the first typing, so this check is weaker than two separate readers. No person has compared the tables with the pages yet. `fetch.py` gets the images, so that a person can do it.

## Uncertainty

- Not every number was measured at its temperature. Bromomethane at 95 °C comes from lower temperatures, 1-bromo-2,2-dimethylpropane at 55 °C from higher ones, and bromoethane at 95 °C from its value at 55 °C with E = 21 kcal/mol.
- The authors write that they do not claim great accuracy for A and E, which come from two temperatures.

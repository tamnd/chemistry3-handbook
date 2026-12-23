# Citation

L. C. Bateman, K. A. Cooper, E. D. Hughes, C. K. Ingold, "Mechanism of substitution at a saturated carbon atom. Part XIII", *Journal of the Chemical Society* 1940, from page 925, https://doi.org/10.1039/jr9400000925. The book reference is `bateman1940`. The numbers come from the scan of the journal at the Internet Archive, read on 2026-12-23.

## Files

- `extract/bromides.csv`: Table I, page 931. Rates of the substitution of four bromides in 80 % aqueous ethanol at 55.0 °C, in the solvent by itself (`k1`) and with sodium hydroxide (`k2`). The last column is the authors' own sum for 1 mol/L sodium hydroxide. The values that the paper quotes from another author are left out.

## Two typings

`extract/` was typed from the page images. `typed-again/` was typed in a second reading of the same images. The two are the same in each cell. The same program made both, and it had seen the first typing, so this check is weaker than two separate readers. No person has compared the tables with the pages yet. `fetch.py` gets the images, so that a person can do it.

## Uncertainty

- The paper gives no errors in the table. The values of 2-bromo-2-methylpropane were extrapolated from lower temperatures.
- The part that makes alkene was taken off by the authors: none for bromoethane, a measured part for 2-bromopropane with base, and 19 % for 2-bromo-2-methylpropane, which they say may be 2 % out.
- `k1` is a first-order constant and not the constant of one mechanism. The authors write on page 932 that this reaction may be bimolecular (with the solvent as the partner) for bromomethane, essentially so for bromoethane, partly so for 2-bromopropane, and unimolecular for 2-bromo-2-methylpropane.

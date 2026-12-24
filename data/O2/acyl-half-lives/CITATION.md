# Citation

W. Mabey, T. Mill, "Critical review of hydrolysis of organic compounds in water under environmental conditions", *Journal of Physical and Chemical Reference Data* 7 (1978) 383 to 415, https://doi.org/10.1063/1.555572. The scan is open at https://srd.nist.gov/JPCRD/jpcrd114.pdf and was read on 2026-12-24. The book reference is `mabey1978`.

## Files

- `extract/esters.csv`: eleven rows of Table 5.6, page 411. Rates in water at 298 K and pH 7. `ka_h_per_s` is the constant with acid times the concentration of the protons, `kb_oh_per_s` the constant with base times the concentration of hydroxide, both at pH 7, so divide by 1e-7 mol/L to get the constants. `kn_per_s` is the part of the water, `kh_per_s` the sum. An empty cell is a dash in the table.
- `extract/amides.csv`: six rows of Table 5.8, page 413, for 298 K and pH 7.

Rows that the chapter does not use are left out.

## Two typings

`extract/` was typed from the page images. `typed-again/` was typed in a second reading of the same images. The two are the same in each cell. The same program made both, and it had seen the first typing, so this check is weaker than two separate readers. No person has compared the tables with the pages yet.

## Uncertainty

- The tables print two or three digits and no uncertainty.
- The amides were measured at 348 K, and the authors carried the constants to 298 K. The half-lives of the amides are extrapolations.
- In the row of pentanamide the three printed numbers do not fit together: the two parts give 7.95e-12 per second, and 1.96e-12 is printed. With 1.41e-5 in the place of 7.41e-5 the sum is 1.95e-12. The file has the numbers as printed. `fetch.py` names this row and does not count it as a fault.
- In the row of N-ethylacetamide the sum is 3 percent larger than the printed constant.

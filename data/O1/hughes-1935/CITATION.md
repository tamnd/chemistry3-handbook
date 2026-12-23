# Citation

E. D. Hughes, F. Juliusburger, S. Masterman, B. Topley, J. Weiss, "Aliphatic substitution and the Walden inversion. Part I", *Journal of the Chemical Society* 1935, 1525 to 1529, https://doi.org/10.1039/jr9350001525. The book reference is `hughes1935`. The numbers come from the scan of the journal at the Internet Archive, read on 2026-12-23.

## Files

- `extract/runs.csv`: Table III, page 1528, all six runs. The angle in degrees of light turned by the solution, in a tube of 2 dm, against the time. `a_mol_per_l` is 2-iodooctane and `b_mol_per_l` sodium iodide, both in dry propanone.
- `extract/exchange.csv`: Table I, page 1527. The rate of the exchange of iodine from the count of radioactive iodine, with 0.1377 mol/L 2-iodooctane. Experiment 5 was made at 30.9 °C; the row has the value that the paper corrected to 30.0 °C.
- `extract/compared.csv`: Table IV, page 1529. Both rates brought to 0.1377 mol/L 2-iodooctane, 0.1600 mol/L sodium iodide and 30.0 °C by the authors.
- `extract/constants.csv`: Table II, page 1528, the constants of the inversion at four temperatures.

## Two typings

`extract/` was typed from the page images. `typed-again/` was typed in a second reading of the same images. The two are the same in each cell. The same program made both, and it had seen the first typing, so this check is weaker than two separate readers. No person has compared the tables with the pages yet. `fetch.py` gets the images, so that a person can do it.

## Uncertainty

- The paper gives the mean rates as 3.00 ± 0.25 (exchange) and 2.88 ± 0.03 (inversion) in 10⁻⁵ mol/(L s), and 10 % as the error of the count of radioactivity.
- The angles have two decimals, so 0.01° is the smallest step.
- The optical text of the scan has 1.61 for 1.51 (experiment 11, time 0) and 3403 for 3493. The images show 1.51 and 3493.

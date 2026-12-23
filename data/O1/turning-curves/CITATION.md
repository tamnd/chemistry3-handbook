# Citation

*NIST Computational Chemistry Comparison and Benchmark Database*, NIST Standard Reference Database Number 101, Release 22, May 2022, editor Russell D. Johnson III, <https://cccbdb.nist.gov/>, the pages of the experimental barriers to internal rotation of ethane and butane, read on 2026-12-23. The book reference is `cccbdbrotation2022` in `refs/cccbdbrotation2022.yaml`.

- Ethane: the page names L. V. Gurvich, I. V. Veyts and C. B. Alcock, *Thermodynamic Properties of Individual Substances*, 1989.
- Butane: the page names W. A. Herrebout, B. J. van der Veken, A. Wang and J. R. Durig, *J. Phys. Chem.* 99 (1995) 578-585, doi: 10.1021/j100002a020.

We did not open the book or the paper.

## Files

`extract/curves.csv` has the molecule, the turn angle in degrees (0 when the two ends hide each other), and the energy in kJ/mol and in cm⁻¹. There are 25 points for ethane and 29 for butane.

## Uncertainty

- The pages give no errors.
- Nobody measures such a curve point by point. The authors measure the light that the gas takes up, or the amounts of the two forms at several temperatures. Then they fit a curve with a few terms. `fetch.py --check` computes each point again from the terms that the page prints.
- The page of ethane has the heading "ethane cation". The registry number and the height, 12.25 kJ/mol, are those of the molecule ethane.

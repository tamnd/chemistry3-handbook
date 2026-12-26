# Citation

M. König, S. Bulik and H.-G. Holzhütter, "Quantifying the contribution of the liver to glucose homeostasis: a detailed kinetic model of human hepatic glucose metabolism", *PLoS Computational Biology* 8 (6), e1002577 (2012), <https://doi.org/10.1371/journal.pcbi.1002577>. The reference of the book is `konig2012`. The numbers are in the model file of the paper (Dataset S1, SBML), read on 2026-12-25.

## What the numbers are

The model of the authors needs an amount of each substance to start with. They took most amounts from older measurements in livers, and most of these livers were from rats. So the table is a set of reasonable values for one liver and no measurement in one liver.

## Files

- `extract/concentrations.csv`: 20 substances in the watery inside of the cell (`cyto` in the model), in mmol/L. `phosphate` stands for all forms of free phosphate.

## Uncertainty

- The authors give no doubt for the single values. The value for 1,3-bisphosphoglycerate, 0.3 mmol/L, has no source in their table, and it is 300 times the value for red blood cells. It cancels in the sums for a whole road.
- With these values some of the shared steps have a Gibbs energy above zero in the direction in which they run (step 5 of glycolysis +10.7 kJ/mol). So the single shared steps must not be read from this table. The text uses the sum of the seven shared steps and the steps that are not shared.
- The chapter uses standard values for 25 °C at 37 °C.

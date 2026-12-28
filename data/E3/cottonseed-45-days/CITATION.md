# Citation

- Two cottonseed oils at 60 °C: Z. He, S. Nam, S. I. Rogers, S. M. Pelitire and O. M. Olanya, "Storage Quality and Tocopherol Content of Crude Glandless Cottonseed Oil Under Accelerated Oxidation Conditions in Comparison with Commercial Cottonseed Oil", *Foods* 15, 1680 (2026), https://doi.org/10.3390/foods15101680. The book reference is `he2026oil`.
- Walnut oil at 40 °C and 70 °C: J. Caño-Ochoa, A. Ruiz-Aracama and M. D. Guillén, *Antioxidants* 11, 604 (2022), https://doi.org/10.3390/antiox11040604, PMC9031923. The book reference is `canoochoa2022`.

## Files

- `extract/two-oils.csv`: Table 1 of He and others without the acid value. `peroxide_...` is the peroxide value in meq/kg, `anisidine_...` the p-anisidine value, `_sd` the standard deviation of three tubes. "crude" is the oil that the authors call c-CSO, "refined" the oil from a shop, r-CSO.
- `extract/tocopherol.csv`: alpha- and gamma-tocopherol of the two oils in mg/kg. The values of day 0 are in the text of the paper. All others are read by eye from Figure 3, to about 5 mg/kg for the crude oil and 0.3 mg/kg for the refined one.
- `extract/walnut.csv`: Table 1 of Caño-Ochoa and others. Rates of loss in mmol for each mole of triglyceride and day, in two stages, with the first and the last day of each stage. W is the walnut oil, W02 and W2 are the same oil with 0.2 and 2 percent of added alpha-tocopherol. An empty place means that the paper gives only one stage.

`python3 -I fetch.py DIR` gets the two papers and looks for each number of the two tables in them. The numbers from the figure cannot be checked in this way. The second reader of the chapter, a program and no person, read them again from the same figure and found the same values within these limits. The straight line through our gamma values of the crude oil falls by 12.05 mg/kg a day, and the line that the authors print in the figure falls by 12.06.

`SHA256SUMS` has the checksums of the two papers as they came on 2026-12-28. All 46 numbers of the two tables were in them on this day. The first is a web page, so its checksum can change while the paper stays the same.

## Uncertainty

- `two-oils.csv` gives the standard deviation of three tubes beside each value. For the peroxide value it is large, up to 22.5 meq/kg at 61.56, so most steps from one day to the next are smaller than it.
- `tocopherol.csv` is read from a graph, to about 5 mg/kg for the crude oil and 0.3 mg/kg for the refined one. Only the values of day 0 are printed.
- `walnut.csv` has the slopes of straight lines. The paper gives no error for a slope, only the correlation coefficient of each line, which is not in the file.

## What to know before you use them

The cottonseed oils stood in capped tubes of 50 mL with 31 g of oil in each. The walnut oil stood in open dishes, 10 g in a dish of 80 mm. So the second one had far more air for each gram.

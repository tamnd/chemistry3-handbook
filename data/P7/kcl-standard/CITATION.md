# Citation

R. H. Shreiner and K. W. Pratt, *Primary Standards and Standard Reference Materials for Electrolytic Conductivity*, NIST Special Publication 260-142, 2004 edition, <https://www.nist.gov/system/files/documents/srm/260-142-2ndVersion.pdf>.

The book reference is `shreiner2004` in `refs/shreiner2004.yaml`.

## What was measured

The conductivity of three solutions of potassium chloride in water, in a cell whose length and area are known from a ruler and not from another liquid. Such solutions are the known liquids with which all other cells are compared.

## Files

| File | Page | What it holds |
| --- | --- | --- |
| `extract/table-4.csv` | 9 | `t_C`, the temperature in °C, then the conductivity of the solutions with 0.01, 0.1 and 1 mol/kg, and of the water that was used, all in µS/cm. 1 µS/cm is 10⁻⁴ S/m |

The conductivity of the water is not in the three other columns. The row for 18 °C has no value for 1 mol/kg in the report, so it is left out.

## Uncertainty

- Table 4 of the report prints two standard uncertainties beside each value. At 25 °C they are 0.42 of 1408.23, 5.1 of 12 824.6 and 43 of 108 620 µS/cm, so 0.03 to 0.04 percent.
- The polynomials of Table 5 give each value again within 0.01 percent.

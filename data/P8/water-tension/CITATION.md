# Citation

International Association for the Properties of Water and Steam, IAPWS R1-76(2014), *Revised Release on Surface Tension of Ordinary Water Substance* (2014). Available from <https://iapws.org>. The book reference is `iapws2014`.

## What this is

Table 1 of the release has values of the surface tension of water against its own vapour from 0.01 to 370 °C. The heading of the column says "experimental". They are recommended values: a working group read the measurements of many laboratories and chose one value and one uncertainty for each temperature. They are not the readings of one laboratory, so their small distance from the curve says nothing about the scatter of an experiment.

## Files

| File | What it holds |
| --- | --- |
| `extract/tension.csv` | 75 rows: `t_C`, the temperature; `gamma_mN_m`, the recommended value; `uncertainty_mN_m`, its uncertainty; `formula_mN_m`, the value of the equation, as the release prints it |

A program read the rows from the text of the PDF file. `fetch.py --check` computes the last column again with the equation and compares it. No person has compared the rows with the page.

## Uncertainty

- The release gives an uncertainty for each row: 0.36 mN/m at 25 °C, about half of a percent.
- The temperatures are on the scale ITS-90.

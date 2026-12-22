# Citation

International Association for the Properties of Water and Steam, IAPWS R10-06(2009), *Revised Release on the Equation of State 2006 for H2O Ice Ih* (2009). Available from <https://iapws.org>.

International Association for the Properties of Water and Steam, IAPWS SR1-86(1992), *Revised Supplementary Release on Saturation Properties of Ordinary Water Substance* (1992). Available from <https://iapws.org>.

The book references are `iapws2009` and `iapws1992` in `refs/`.

## What this is

These are two formulas, and not single measurements. The first is one equation for ice from 0 K to the melting point. R. Feistel and W. Wagner fitted it to the measurements of many laboratories, and among them is the heat capacity from 15 to 273 K of Giauque and Stout (1936). The second gives the pressure of the vapour above liquid water.

A table with the single readings of one laboratory would be better for a lab about scatter. The paper of 1936 is not open to read, so this folder does not have it.

## Files

| File | What it holds |
| --- | --- |
| `extract/ice-coefficients.csv` | The coefficients of Table 2 of the first release that count at normal pressure |
| `extract/vapour-pressure-coefficients.csv` | The six coefficients of equation (1) of the second release, each with the exponent of its term |
| `extract/check-values.csv` | Values that the releases print to test a program |
| `extract/ice-heat-capacity.csv` | Computed by `fetch.py --write`: the heat capacity of ice at 0 K, each 10 K up to 270 K, and 273.15 K, for a kilogram and for a mole |

A program typed the coefficients from the page images. For the ice, a second program read them from the text of the PDF file and got the same numbers. The release on the vapour is a scan without text, and its coefficients were typed once. With the coefficients of both the formulas give the check values of the releases again, in all the printed digits. No person has compared them with the pages yet.

## Uncertainty

- The first release states a standard uncertainty of 2 percent for the heat capacity, and of 2 J/(kg K) for the entropy, at normal pressure. For a mole the second one is 0.04 J/(mol K).
- The small uncertainty of the entropy is not the uncertainty of the sum of heat over temperature. It comes from the count at 0 K and from the tabulated entropy of liquid water at 25 °C, and that entropy is one of the data of the fit (Feistel and Wagner 2006, table 5 and section 4.2). For the way from below, use 12 J/(kg K), or 0.2 J/(mol K), which Giauque and Stout gave from their heat capacities (same section).
- A formula has no scatter. The points of the table lie on a smooth curve because they come from one equation, and this says nothing about the error.
- The release says that the measurements between 60 K and 100 K scatter more than the laboratories expected.
- Two values of the entropy at 0 K are in the release. `s0_absolute` is computed from the places of the hydrogen atoms (189.13 J/(kg K)). `s0_iapws95` sets the entropy of liquid water at the triple point to zero.

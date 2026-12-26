# Citation

Joseph F. Masi and Benjamin Petkof, "Heat Capacity of Gaseous Carbon Dioxide", *Journal of Research of the National Bureau of Standards* **48**, 179-187 (1952), Research Paper 2303. doi:[10.6028/jres.048.025](https://doi.org/10.6028/jres.048.025).

The book reference is `masi1952` in `refs/masi1952.yaml`.

## What was measured

Carbon dioxide flowed at a steady speed through a calorimeter with an electric heater. From the power, the flow and the warming the authors found the heat capacity at four temperatures and at three pressures. They laid a straight line through the three pressures and read it at zero pressure. Before that they tested the apparatus with oxygen at 1 atm. For oxygen they took the part of the pressure from an equation for the gas.

## Files

| File | Page | What it holds |
| --- | --- | --- |
| `extract/oxygen.csv` | 186 | Table 3(a): the temperature in °C; the heat capacity at 1 atm; the part that comes from the pressure; the heat capacity at zero pressure; the value from spectra. All in units of the gas constant |
| `extract/carbon-dioxide.csv` | 186 | Table 3(b): the temperature in °C; the heat capacity at 1.5, 1.0 and 0.5 atm; the heat capacity at zero pressure; the value of Benedict from spectra; the change for each atmosphere |

Table 3 has a second row from spectra, by Wagman, for two temperatures (4.600 and 4.799). It is not in the file.

## Units

All heat capacities are divided by the gas constant, so they have no unit. This is the way of the paper.

## Two typings

The table was typed two times from an image of the page, the first time row by row and the second time column by column. The same program typed both, and it knew the first typing. No person has compared the table with the paper yet. `fetch.py --check` compares the two typings and does the step to zero pressure again.

## Uncertainty

- The authors say that the error of a heat capacity at one pressure should not be larger than 0.1 percent, and that the values at zero pressure should be good to 0.15 percent (page 186).
- The sample of oxygen at -30 °C had 0.2 percent of other gas in it, probably nitrogen from the air. The value from spectra is corrected for this (page 179 and the footnote of the table).
- The numbers of oxygen test the apparatus. They come from the same laboratory as the older set `oxygen-heats-1947`, with a later form of the same apparatus.

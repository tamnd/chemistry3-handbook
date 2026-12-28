# Citation

**The prices are invented.** No firm has them, and the coin is invented, too. Cite the set as "invented prices of one tonne of methanol by two ways, Chemistry 3.0, data set two-ways-to-a-tonne". Do not use it as evidence about a real works.

## What it is

What one tonne of methanol needs when it is made from natural gas and when it is made from carbon dioxide, and what each thing costs. `extract/two-ways-to-a-tonne.csv` has 9 rows, and its last column says for each number where it comes from:

- *From the equation:* the masses of carbon dioxide and hydrogen, from CO2 + 3 H2 giving CH3OH + H2O and the molar masses 44.009, 2.016 and 32.042 g/mol.
- *Computed in the chapter:* the shares at equilibrium, for ideal gases.
- *From a paper:* about 50 MWh of electricity for one tonne of hydrogen from water (`schueth2026` in `refs/`, https://doi.org/10.1002/anie.202522234). It is the only number here from a paper.
- *Invented:* all prices, the natural gas for one tonne, the electricity for machines, and the coins for building and people. They were chosen to have the right size.

`fetch.py --check` makes the table again and tests the sums of the lab `lab:mtl-two-ways-to-a-tonne`.

## Uncertainty

An invented number has none. The question of the lab is how the answer moves when a price moves, and not what methanol costs.

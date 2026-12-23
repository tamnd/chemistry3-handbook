# Citation

Marisa, G., Kapala, J., Mafuru, T., Matinde, R., Kimaro, E. and Kaale, E. (2024). Quality evaluation of locally manufactured paracetamol tablets in East Africa. *BioMed Research International* 2024, 9437835. <https://doi.org/10.1155/2024/9437835>

`fetch.py` reads the open text of the article (PMC11416170) from Europe PMC and takes the numbers from Table 1 (time to fall apart) and Table 4 (percent dissolved). Read on 2026-12-23.

## What it is

Six kinds of tablet with 500 mg of paracetamol each, from makers in East Africa. `extract/tablets.csv` has one row for each kind: the minutes until the tablet has fallen apart, and the percent of the active ingredient that is dissolved after 15 to 120 minutes. Both tests are done in a glass vessel at 37 °C with 900 mL of liquid. The first test has a limit of 15 minutes for a tablet with no coat.

The article gives brand names. This set has the letters A to F in their place, in the order of the table, because the chapter compares tablets and gives no advice to buy one.

## Uncertainty

The article gives means. The set has no scatter, and the last digit of a percent is smaller than the difference between two tablets of one kind. A glass vessel is no stomach: nothing here says how fast a medicine works in a person.

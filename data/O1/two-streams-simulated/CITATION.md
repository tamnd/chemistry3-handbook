# Citation

**Simulated.** Nobody measured these six rates. `fetch.py` makes them with the random numbers of Python, described at <https://docs.python.org/3/library/random.html>. Cite the set as "simulated rates, Chemistry 3.0, data set two-streams-simulated". Do not use it as evidence about real 2-bromopropane.

## What it is

The rate constant of the loss of 2-bromopropane at 55 °C in alcohol with 20 % of water, for six concentrations of base, for the data lab `lab:sub-line-with-intercept` in Chapter 8 of O1. `extract/rates.csv` has the concentration of the base in mol/L and the rate constant in 10⁻⁵ 1/s.

What the program puts in:

| Quantity | Value |
| --- | --- |
| Constant of the stream that does not need the base | 0.237 × 10⁻⁵ 1/s, from the data set `rates-1940` |
| Constant of the stream that needs the base | 4.75 × 10⁻⁵ L/(mol s), from the data set `rates-1940` |
| One rate | a standard deviation of 3 % of its own size, then rounded to three digits |

## The seed

The seed is 1. The seeds 2 and 3 give the same picture: the best line starts at 0.24 to 0.25 and has a slope of 4.6 to 4.7.

## Uncertainty

The scatter of 3 % is our choice, and a real experiment has faults of other kinds too. The program takes both constants as the same at each strength of the base. In a real flask the salt of the base changes the first constant a little. The loss also has a part that makes an alkene, and the program does not count it.

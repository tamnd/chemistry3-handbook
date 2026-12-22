# Citation

E. Rutherford, "A radio-active substance emitted from thorium compounds", *Philosophical Magazine*, series 5, 49 (January 1900), 1-14, Table III. DOI <https://doi.org/10.1080/14786440009463821>.

The table was read in the reprint of ChemTeam, <https://www.chemteam.info/Chem-History/Rutherford-half-life.html>. The reprint follows the first volume of the collected papers. Nobody has compared the numbers with the pages of 1900.

The book reference is `rutherford1900` in `refs/`.

## What was measured

A slow stream of air passed over thorium oxide in a paper box and carried a radioactive gas, the emanation, into a metal cylinder. A battery of 100 volts sent a small current through the air in the cylinder, and an electrometer measured it. The current became constant after some minutes. Then the stream of air was stopped, and the current was read at the times of the table.

This is a data set to analyse. Do not do the experiment: thorium oxide and its gas are radioactive.

## Files

| File | What it holds |
| --- | --- |
| `extract/run.csv` | The 8 readings. `t_s`: seconds after the air was stopped. `current`: the current as a share of the current before the stop |

## Uncertainty

- The paper gives no error, neither for the times nor for the currents. The currents have two digits, so rounding alone can be 3 % of the smallest reading.
- The paper says that the half-life is "about one minute". A line through the logarithms of all eight readings gives 60.6 s, with an uncertainty of 2.2 s from the scatter. This number is computed here. It is not in the paper.
- The gas is radon-220. Its evaluated half-life of today is 55.8 s with an uncertainty of 0.3 s (`lnhb`).

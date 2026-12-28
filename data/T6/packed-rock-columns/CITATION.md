# Citation

A. Cherkaev, S. T. L. Harrison and J. Petersen, "Systematic study of liquid and solute flow in packed rock beds in the context of heap leaching: residence time distribution", University of Cape Town, dataset (2019). doi:[10.25375/uct.7645043.v1](https://doi.org/10.25375/uct.7645043.v1).

The book reference is `cherkaevdata2019` in `refs/cherkaevdata2019.yaml`. How the columns were built and measured stands in the thesis of the first author, `cherkaev2019`, [hdl 11427/36758](https://hdl.handle.net/11427/36758).

## What was measured

A plastic column, 30 cm high and nearly 20 cm wide inside, is full of crushed rock. Water comes in at one point in the middle of the top and trickles down. Air stays in the gaps. After one to five days the water is changed for water with a little salt, and later back to plain water. A cell at the outlet reads how well the water conducts. Our extract starts with the change back, so it shows how the salt is washed out.

## Files

`fetch.py` reads three of the files and writes two. Nobody typed a number of a run.

| File | Column | What it holds |
| --- | --- | --- |
| `runs.csv` | `run` | the column, P21 or P22, and slow or fast flow |
| | `flow`, `area` | the flow in litres for each square metre and hour, and the cross section in square metres |
| | `water` | the water in the column in kilograms: the whole, minus the dry rock, minus the empty column |
| | `k`, `beta` | the line of calibration of the authors, volts = k c^beta |
| | `switch_hours` | the time of the switch in the record of the source |
| `washing-out.csv` | `hours` | the time since the switch |
| | `volts` | the reading of the cell, not changed |

## Uncertainty

- **The zero.** We call the last reading of each run zero. The level before the salt came differs from it. With that level as zero the slow run of P22 has a mean of 10.0 h in place of 8.6 h, and a spread of 1.0 in place of 0.7. This remark is ours.
- **The end.** The late readings are small and stand far to the right, so they pull at the spread. If you cut the slow run of P22 after three space times, the spread falls to 0.56.
- **The water** comes from weighings that are written in steps of 10 g, and 890 g is the water in P22.
- **The number of Peclet** of the slow run of P22 lies somewhere between 0 and 3, for the two reasons above. With the level before the salt as zero no number of Peclet fits. The runs of the other column, P21, have spreads of 1.11 (slow) and 0.85 (fast) with the last reading as zero.
- Each run was done once with each column.

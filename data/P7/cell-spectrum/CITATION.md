# Citation

Manuel Moertelmaier, Manuel Kasper and Simon Clark, "EIS data of 54 21700 cells", Zenodo (2025), doi:10.5281/zenodo.15422339. The book reference is `moertelmaier2025`.

The record was read on 2026-12-24 at <https://zenodo.org/records/15422339>.

## What it is

The impedance of 54 closed lithium-ion cells of the size 21700, with NMC811 in one electrode, at 30 percent of their charge. The record says that a Keysight SL1007A Scienlab Battery Test System sent a wave of current ("galvanostatic mode") and read the voltage. Each cell has 44 frequencies from 10,000 Hz to 0.05 Hz.

## Files

| File | What it holds |
| --- | --- |
| `extract/first-cell.csv` | the table `ID01.csv` of the record: frequency in hertz, the real part and the imaginary part of the impedance of the whole cell in ohm |
| `extract/all-cells.csv` | the 54 tables one below the other, with the number of the cell in the first column |

The imaginary part has its own sign: it is negative where the current is ahead of the voltage. The book plots it with the other sign, upward.

## Uncertainty

- The record gives no error for a reading. It does not say how high the wave of current was, how warm the cells were, or how the leads were joined to them.
- The points from the fastest waves have a share of the leads in them. Above 1500 Hz the leads have the larger share of the imaginary part.
- The tables have up to fifteen digits. The points of the first cell lie about 0.03 thousandths of an ohm from the best smooth curves that we found.

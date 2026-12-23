# Citation

**Simulated.** Nobody measured these readings. `fetch.py` makes them. Cite the set as "made up readings, Chemistry 3.0, data set five-flames". Do not use it as evidence about a real flame.

## What it is

What an eye and a small spectroscope would show for five flames, each with a trace of the chloride of one metal. It belongs to the supervised lab `lab:fla-flame-colours` in Chapter 5 of S13. `extract/flames.csv` has the colour, the thin lines in nm and the place of the bands.

The lines are the strong lines of lithium, sodium, potassium and strontium in the NIST Handbook of Basic Atomic Spectroscopic Data (J. E. Sansonetti and W. C. Martin, 2005, doi:[10.1063/1.1800011](https://doi.org/10.1063/1.1800011), reference `sansonetti2005`), read on 2026-12-22 and rounded to 1 nm. That the red of strontium comes from molecules and not from single atoms is in E. M. Bulewicz (*Nature* 177, 670, 1956, doi:[10.1038/177670a0](https://doi.org/10.1038/177670a0), reference `bulewicz1956`).

## What is left out

Weak lines, the bands of copper with their places, and the glow of hot soot. We put the trace of sodium into flames 4 and 5, because a task of the lab asks about it.

## Uncertainty

The lines are rounded to 1 nm, and a small spectroscope reads its scale to about 5 nm. So the numbers are finer than such an instrument is. The two lines of sodium (589.0 and 589.6 nm) and the two of potassium (767 and 770 nm) stand as one line each. The colours are words for what an eye would see, and two persons may choose two words.

"""S15, Chapter 11, fig:bur-data-lab-readings. The simulated readings of data/P2/vinegar-titration, with an empty column."""

from _s15 import page, table
from _s15_11 import readings

from chb.figlib import FULL, figure

ROWS = [[n, a, b, None] for n, a, b in readings()]
assert len(ROWS) == 5


@figure("s15-11-data-lab-readings", size=(FULL, 2.0), kind="drawing",
        alt="A table with the columns run, start, end and volume, all in mL. " + " ".join(f"Run {n}: {a} and {b}." for n, a, b, _ in ROWS) + " The column for the volume is empty.")
def f(c):
    page(c, FULL, 2.0)
    table(c, 1.2, 4.95, [2.0, 3.0, 3.0, 3.0], ROWS, heads=["run", "start, mL", "end, mL", "volume, mL"], high=0.8, head=0.66)

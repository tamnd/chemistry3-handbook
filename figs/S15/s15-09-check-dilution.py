"""S15, Chapter 9, fig:mlr-check-dilution. Four windows with 12, 9, 6 and 3 dots."""

from _s15 import page
from _s15_09 import window

from chb.figlib import FULL, figure

COUNTS = {"A": 12, "B": 9, "C": 6, "D": 3}


@figure("s15-09-check-dilution", size=(FULL, 1.55), kind="particles",
        alt="Four windows of the same size. " + " ".join(f"Window {k} has {n} dots." for k, n in COUNTS.items()))
def f(c):
    page(c, FULL, 1.55)
    for i, (name, n) in enumerate(COUNTS.items()):
        window(c, 0.4 + 3.27 * i, 0.75, 2.75, n, 11 + i, name=name)

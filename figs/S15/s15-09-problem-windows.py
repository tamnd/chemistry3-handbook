"""S15, Chapter 9, fig:mlr-problem-windows. Four windows with 9, 18, 4 and 10 dots."""

from _s15 import page
from _s15_09 import window

from chb.figlib import FULL, figure

COUNTS = {"1": 9, "2": 18, "3": 4, "4": 10}


@figure("s15-09-problem-windows", size=(FULL, 1.55), kind="particles",
        alt="Four windows of the same size with dots to count. " + " ".join(f"Glass {k}: {n} dots." for k, n in COUNTS.items()))
def f(c):
    page(c, FULL, 1.55)
    for i, (name, n) in enumerate(COUNTS.items()):
        window(c, 0.4 + 3.27 * i, 0.75, 2.75, n, 41 + i, name=f"glass {name}")

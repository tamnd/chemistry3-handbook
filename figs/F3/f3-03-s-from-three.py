"""F3, Chapter 3, fig:sca-s-from-three. Simulated samples of three and of thirty readings, and the s of each."""

import random

from _f3_03 import MEAN, SPREAD, deviation

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

random_numbers = random.Random(3)
THREE = [deviation([random_numbers.gauss(0, 1) for _ in range(3)]) for _ in range(30)]
THIRTY = [deviation([random_numbers.gauss(0, 1) for _ in range(30)]) for _ in range(30)]
# For three readings the share below k sigma is 1 - exp(-k**2): 19 of 30 below sigma are expected, and 6.6 below half.
assert sum(v < 1 for v in THREE) == 20 and sum(v < 0.5 for v in THREE) == 6
assert 0 < min(THREE) < 0.05 and 2.3 < max(THREE) < 2.5
# The scatter of s is 0.46 sigma for three readings and 0.13 sigma for thirty (exact, for the bell).
assert abs(deviation(THREE) / 0.463 - 1) < 0.3 and abs(deviation(THIRTY) / 0.131 - 1) < 0.3


@figure("f3-03-s-from-three", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Two graphs with 30 dots each and a line at the true standard deviation. Left, for samples of three readings, "
            "the dots lie anywhere from nearly 0 to 2.4 times the true value, 20 of them below the line. Right, for "
            "samples of thirty, all dots lie between 0.7 and 1.25 times the true value.")
def s_from_three(c):
    for x0, values, words in ((0, THREE, "3 readings in each sample"), (7.3, THIRTY, "30 readings in each sample")):
        f = ph.Frame(c, (0, 31), (0, 2.6), box=(x0, 0, x0 + 6.3, 4.2))
        left = x0 == 0
        f.axes("", "", xticks=[1, 10, 20, 30], yticks=[0, 1, 2], yticklabels=["0", r"\sigma", r"2\sigma"],
               grid=False, over=(0.4, 0.05))
        c.segment(f(0, 1), f(31, 1), color=MEAN, width=1.1)
        for n, v in enumerate(values, 1):
            c.point(f(n, v), color=SPREAD, r=2.1)
        c.text(f(1, 2.85), words, pos="right", gap=0)
        if left:
            c.label(f(-1.9, 2.85), "s", pos="left", gap=0, color=SPREAD)
        c.text(f(31, -0.52), "number of the sample", pos="left", gap=0)

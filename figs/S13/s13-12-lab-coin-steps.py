"""S13, Chapter 12, fig:dec-lab-coin-steps. The coins left after each throw: expected, one run, and the mean of four runs."""

import random

from _s13 import page
from _s13_12 import ALPHA, LIVE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def coins(seed):
    dice, n, out = random.Random(seed), 20, [20]
    for _ in range(5):
        n = sum(dice.random() < 0.5 for _ in range(n))
        out.append(n)
    return out


RUNS = [coins(s) for s in (8, 9, 10, 11)]
MEAN = [sum(x) / 4 for x in zip(*RUNS, strict=True)]
WANT = [20 / 2**k for k in range(6)]
assert RUNS[0] == [20, 14, 7, 4, 2, 1] and MEAN == [20.0, 10.25, 5.5, 3.0, 2.0, 1.0]
assert sum(abs(a - b) for a, b in zip(MEAN, WANT, strict=True)) < sum(abs(a - b) for a, b in zip(RUNS[0], WANT, strict=True))


def steps(f, row):
    pts = []
    for k, n in enumerate(row):
        pts += [f(k, n), f(k + 1, n)] if k < 5 else [f(k, n), f(5.6, n)]
    return pts


@figure("s13-12-lab-coin-steps", size=(FULL, 2.8), kind="graph",
        alt="A graph of the coins left against the number of throws, from 0 to 5. A line of dashes goes down in steps: 20, 10, 5, 2.5, "
            "1.25, 0.625. A full line is one run of a program and lies above it for the first four throws. Dots show the mean of four runs, "
            "close to the line of dashes.")
def graph(c):
    page(c, FULL, 2.8)
    f = ph.Frame(c, (0, 5.7), (0, 22), box=(1.3, 1.3, 12.6, 6.2))
    f.axes("", r"\text{Coins left}", "", "", xticks=range(6), yticks=(0, 5, 10, 15, 20))
    c.text((6.95, 0.45), "Throws")
    c.path(steps(f, RUNS[0]), color=LIVE, width=1.8)
    c.path(steps(f, WANT), color="ink", width=1.1, dash="dashed")
    for k, m in enumerate(MEAN):
        c.point(f(k + 0.5 if k < 5 else 5.3, m), color=ALPHA, r=2.8)
    x = 8.3
    for y, words in ((5.6, "expected"), (5.0, "one run"), (4.4, "mean of four runs")):
        c.text((x + 0.95, y), words, pos="right", size="footnotesize")
    c.segment((x, 5.6), (x + 0.75, 5.6), color="ink", width=1.1, dash="dashed")
    c.segment((x, 5.0), (x + 0.75, 5.0), color=LIVE, width=1.8)
    c.point((x + 0.38, 4.4), color=ALPHA, r=2.8)

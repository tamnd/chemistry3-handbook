"""B3, Chapter 5, fig:dmg-rate-and-count. Mean waiting times from one rate constant: 5000 purines in a day among 6.2 thousand million pairs."""

import math

from _b3 import DNA, EDGE, page, tint
from _b3_05 import words

YEAR, PAIRS = 365.25 * 86400, 6.2e9
K = 5000 / PAIRS / 86400                # for one purine, in 1/s
from chb.figlib import FULL, figure


@figure("b3-05-rate-and-count", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Three bars on an axis of time that grows by factors of ten from one second to ten thousand years. One cell: 17 seconds. A gene of 1431 pairs: 2.4 years. One letter: 3400 years.")
def rate_and_count(c):
    page(c, FULL, 2.3)
    x0, x1, low, high = 3.6, 12.6, 0.0, math.log10(1e4 * YEAR)
    def at(seconds):
        return x0 + (x1 - x0) * (math.log10(seconds) - low) / (high - low)
    for t, name in ((1, "1 s"), (60, "1 min"), (3600, "1 h"), (86400, "1 day"), (YEAR, "1 y"), (100 * YEAR, "100 y"), (1e4 * YEAR, "10,000 y")):
        c.segment((at(t), 1.1), (at(t), 4.95), color="#E2E5E9", width=0.7)
        words(c, at(t), 0.8, name)
    c.segment((x0, 1.1), (x1, 1.1), color=EDGE, width=1.0)
    ages = (("one letter", 1, "3400 years"), ("a gene of 1431 pairs", 1431, "2.4 years"), ("one cell", PAIRS, "17 seconds"))
    for j, (name, n, said) in enumerate(ages):
        y, t = 4.35 - 1.15 * j, 1 / (K * n)
        value, unit = said.split()
        if abs(t / {"years": YEAR, "seconds": 1}[unit] / float(value) - 1) > 0.03:
            raise ValueError(said)
        c.polygon([(x0, y - 0.24), (at(t), y - 0.24), (at(t), y + 0.24), (x0, y + 0.24)], fill=tint(DNA, 0.35 + 0.2 * j), color=DNA, width=0.8)
        words(c, x0 - 0.2, y, name, "left")
        words(c, at(t) - 0.12 if n == 1 else at(t) + 0.12, y, said, "left" if n == 1 else "right", "white" if n == 1 else "ink")
    words(c, x1, 0.3, "mean time until one purine falls", "left", "mutedtext")

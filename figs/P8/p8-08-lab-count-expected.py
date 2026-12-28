"""P8, Chapter 8: the invented runs of the lab, their means and two straight lines."""

import math

from _p8_08 import EDGE, FULL, SEAT, WRONG, dot, figure, fit, page, plot, poly, says, words

RUNS = {0: (37, 36, 37), 1: (51, 53, 52), 2: (63, 60, 62), 4: (78, 80, 77), 8: (83, 86, 84), 16: (86, 84, 87), 32: (88, 85, 87)}
MEAN = {n: sum(r) / 3 for n, r in RUNS.items()}
assert [round(m, 1) for m in MEAN.values()] == [36.7, 52.0, 61.7, 78.3, 84.3, 85.7, 86.7] and round(MEAN[0] / MEAN[32], 2) == 0.42
UP = fit([(math.log2(n), MEAN[n]) for n in (1, 2, 4)])
LEVEL = fit([(math.log2(n), MEAN[n]) for n in (8, 16, 32)])
MEET = (LEVEL[1] - UP[1]) / (UP[0] - LEVEL[0])
assert 5 < 2 ** MEET < 6


@figure("p8-08-lab-count-expected", size=(FULL, 3.3), kind="graph",
        alt="The number of drops of water in two millilitres against the drops of washing-up liquid in the cup, with the same step for each "
            "doubling. Invented runs: 37 without liquid, then 52, 62, 78, 84, 86 and 87. A steep line and a nearly level line meet between "
            "5 and 6 drops of liquid.")
def expected(c):
    page(c, FULL, 3.3)
    at = plot(c, (1.3, 1.65, 12.8, 7.1), (-1.8, 5.4), (30, 100), (), (40, 60, 80, 100), "drops of washing-up liquid in 100 mL", "drops in 2 mL",
              grid=True)
    where = lambda n: -1.3 if n == 0 else math.log2(n)  # noqa: E731
    for n, runs in RUNS.items():
        p = at(where(n), 30)
        c.segment((p[0], p[1] - 0.08), p, width=0.8)
        words(c, p[0], p[1] - 0.32, str(n))
        for v in runs:
            dot(c, at(where(n), v), "invented", r=2.8)
        x, y = at(where(n), MEAN[n])
        c.segment((x - 0.25, y), (x + 0.25, y), color=EDGE, width=1.6)
    poly(c, at, [(-0.25, UP[1] - 0.25 * UP[0]), (MEET + 0.35, UP[1] + UP[0] * (MEET + 0.35))], WRONG, 1.5)
    poly(c, at, [(MEET - 0.6, LEVEL[1] + LEVEL[0] * (MEET - 0.6)), (5.3, LEVEL[1] + LEVEL[0] * 5.3)], SEAT, 1.5)
    p = at(MEET, UP[1] + UP[0] * MEET)
    c.segment((p[0], p[1] - 0.15), (p[0], 1.65), width=1.1, dash="dashed")
    words(c, p[0] + 0.15, 3.0, ["the lines meet", "at 5 to 6 drops"], pos="right")
    words(c, at(0.9, 0)[0], at(0, 72)[1], "each doubling helps", colour=WRONG, pos="left")
    words(c, at(4, 0)[0], at(0, 93.5)[1], "hardly any more", colour=SEAT)
    words(c, at(-1.3, 0)[0] + 0.4, at(0, 37)[1], "tap water", pos="right", colour=EDGE)
    says(c, 12.9, 0.3, "invented runs, short bars are means")

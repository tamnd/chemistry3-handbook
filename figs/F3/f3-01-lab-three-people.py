"""F3, Chapter 1, fig:val-lab-three-people. Ten levels read by three simulated people, as distances from the mean of the three."""

from _f3_01 import LATER, MEAN, READ, SPREAD
from _f3_01_lab import LEVELS, OFF, OFF_MEAN, PEOPLE, READINGS

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

assert [f"{v:+.2f}" for v in OFF_MEAN] == ["+0.09", "-0.07", "-0.01"] and READINGS[0] == [6.6, 6.3, 6.6]
assert sum(v > 0.001 for v in OFF[0]) == 10 and max(max(r) - min(r) for r in READINGS) < 0.301


@figure("f3-01-lab-three-people", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="Three rows of ten dots, one row for each person. The horizontal axis is the distance from the mean of the three, in "
            "steps of the jug. All dots of the first person lie to the right of zero, most of the second to the left, and those of the third on both sides.")
def lab_three_people(c):
    f = ph.Frame(c, (-0.42, 0.18), (0.3, 3.8))
    c.segment(f(-0.24, 0.3), f(0.18, 0.3), width=0.9)
    for k, words in ((-2, "−0.2"), (-1, "−0.1"), (0, "0"), (1, "+0.1")):
        c.segment(f(0.1 * k, 0.3), f(0.1 * k, 0.2), width=0.8)
        c.text(f(0.1 * k, -0.08), words, pos="center", size="footnotesize")
    c.segment(f(0, 0.3), f(0, 3.8), color="muted", width=0.8, dash="dashed")
    for p, (name, colour) in enumerate(zip(PEOPLE, (READ, LATER, SPREAD), strict=True)):
        row = 3.2 - 1.1 * p
        seen = {}
        for k in range(LEVELS):
            v = round(OFF[p][k], 2)
            seen[v] = seen.get(v, 0) + 1
            c.point(f(v, row + 0.17 * (seen[v] - 1)), color=colour, r=2.3)
        c.segment(f(OFF_MEAN[p], row - 0.32), f(OFF_MEAN[p], row - 0.12), color=MEAN, width=2.2)
        c.text(f(-0.41, row), f"{name} person", pos="right", gap=0, color=colour)
    c.text(f(-0.03, -0.6), "Distance from the mean of the three (steps of the jug)", pos="center")

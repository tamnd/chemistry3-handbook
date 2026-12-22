"""P2, Chapter 13, fig:sea-hawaii-windows. The slope of the pH in every piece of the record, against the length of the piece."""

from _p2_13 import ACID, HOT, MARK, line

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

YEARLY = [(y, [float(r["ph"]) for r in HOT if int(float(r["year"])) == y]) for y in range(1989, 2024)]
YEARLY = [(y, sum(v) / len(v)) for y, v in YEARLY]


def slopes(length):
    pieces = [YEARLY[i:i + length] for i in range(len(YEARLY) - length + 1)]
    return [line(*zip(*p))[0] if length > 2 else p[1][1] - p[0][1] for p in pieces]


SLOPES = {n: slopes(n) for n in range(2, 21)}
assert [(len(SLOPES[n]), sum(s > 0 for s in SLOPES[n])) for n in (2, 5, 6)] == [(34, 16), (31, 3), (30, 0)]
assert not any(s > 0 for n in range(6, 21) for s in SLOPES[n])
ALL = line(*zip(*YEARLY))[0]


@figure("p2-13-hawaii-windows", size=(FULL, 2.9), kind="graph", aspect="auto",
        alt="A graph with the length of a piece of the record across, from 2 to 20 years, and the slope of the pH up. For "
            "2 years the dots spread from minus 0.014 to plus 0.011. They close in like a funnel. From 6 years on all "
            "lie below zero, and at 20 years all lie near minus 0.002.")
def hawaii_windows(c):
    f = pl.Frame(c, (1, 21), (-0.016, 0.013), box=(1.5, 0.7, 14.5, 5.2))
    f.axes("\\text{length of the piece}", "\\text{slope of the pH for a year}", xunit="years", xticks=range(2, 21, 2),
           yticks=(-0.015, -0.01, -0.005, 0, 0.005, 0.01))
    c.segment(f(1, 0), f(21, 0), width=1.4)
    c.segment(f(1, ALL), f(21, ALL), color=MARK, width=1.0, dash="dashed")
    for n, values in SLOPES.items():
        for up in (True, False):
            c.points([f(n, s) for s in values if (s > 0) == up], color=ACID if up else MARK, r=1.8)
    c.text(f(12, 0.0052), "the pH seems to rise", pos="center", color=ACID, halo=True)
    c.text(f(12, -0.0088), "the pH falls", pos="center", color=MARK)
    c.text(f(21.1, ALL), "all 35 years", pos="right", gap=2, color=MARK)

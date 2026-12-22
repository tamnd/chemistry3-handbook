"""F3, Chapter 3, fig:sca-distances. Five results and their distances from the mean, with their signs."""

from _f3_03 import FIVE, MEAN, READ, mean, percent

from chb.figlib import WIDE, figure

STEP = 1.25               # cm for 0.001 percent
assert sum(v - mean(FIVE) for v in FIVE) == 0


@figure("f3-03-distances", size=(WIDE, 2.5), kind="drawing",
        alt="Five rows, one for each result. A vertical line marks the mean, 0.069 percent. The first result lies on the "
            "line. Arrows lead from the line to the other four: 0.002 to the right, 0.001 to the left, 0.002 to the "
            "right and 0.003 to the left. Together the arrows to the right are as long as the arrows to the left.")
def distances(c):
    x = [STEP * (v - 69) for v in FIVE]
    rows = [2.6 - 0.62 * i for i in range(5)]
    c.segment((0, 3.0), (0, -0.35), color=MEAN, width=1.1)
    c.text((0, 3.05), "mean 0.069", pos="above", color=MEAN, gap=2)
    for i, (v, a, y) in enumerate(zip(FIVE, x, rows, strict=True)):
        c.text((-6.9, y), f"{i + 1}.", pos="right", gap=0)
        c.text((-6.3, y), percent(v), pos="right", gap=0)
        d = v - 69
        if d:
            c.arrow((0, y), (a, y), color="ink", width=0.9)
        c.point((a, y), color=READ, r=2.6)
        words = "0" if d == 0 else f"{'+' if d > 0 else '-'}0.00{abs(d)}"
        c.label((a, y), words, pos="left" if d < 0 else "right", gap=5)

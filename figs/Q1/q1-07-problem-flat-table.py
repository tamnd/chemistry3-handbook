"""Q1, Chapter 7, fig:gue-problem-table. Three tables with ramps of the width 0.1, 0.25 and 0.4 of the box."""

from _q1_07 import INK, KINETIC, NEAR, PLUS, area, energy, frame, math, page, table, text, walls

from chb.figlib import figure

H = 2.0
WIDTHS = (0.1, 0.25, 0.4)
for _a in WIDTHS:
    assert abs(energy(table(_a)) - 2 / (math.pi ** 2 * _a * (1 - 4 * _a / 3))) < 1e-3


@figure("q1-07-problem-flat-table", size=(NEAR, H), kind="graph",
        alt="Three boxes. In each a curve rises in a straight line, runs flat and falls in a straight line. The ramps take 0.1, 0.25 and 0.4 of the width of the box.")
def tables(c):
    page(c, NEAR, H)
    for i, a in enumerate(WIDTHS):
        x0 = 0.5 + i * 4.2
        f = frame(c, (0, 1), (0, 1.25), (x0, 1.2, x0 + 3.4, 4.5))
        pts = [(0, 0), (a, 1), (1 - a, 1), (1, 0)]
        area(c, f, pts, PLUS, 0.88)
        c.path([f(*p) for p in pts], color=PLUS, width=1.8)
        walls(c, x0, x0 + 3.4, 1.2, 4.6)
        for s in (a, 1 - a):
            c.segment(f(s, 0), f(s, 1), color=KINETIC, width=0.7, dash="dotted")
        text(c, x0 + 1.7, 0.6, f"$a = {a}$", INK)

"""S13, Chapter 10, fig:tre-problem-judge-the-rows. Three properties of row 3, each as a graph without a name."""

from _s13 import page
from _s13_10 import PRICE, RADIUS, ROWS, Z, counts

from chb.figlib import FULL, figure

NAMES = ROWS[3]
SETS = (("A", [PRICE[s] for s in NAMES], 17.5), ("B", [len(counts(Z[s])) for s in NAMES], 5.0), ("C", [RADIUS[s] for s in NAMES], 190.0))
down = [i for i in range(1, 8) if SETS[0][1][i] < SETS[0][1][i - 1]]
assert [NAMES[i] for i in down] == ["Al", "S"]


@figure("s13-10-problem-judge-the-rows", size=(FULL, 2.0), kind="graph",
        alt="Three graphs for the elements from sodium to argon, with no name on the upright axis. Graph A climbs, with small dips at aluminium and at sulfur. Graph B is flat. Graph C "
            "falls, fast at first and then slowly, with a small rise at argon.")
def rows(c):
    page(c, FULL, 2.0)
    for k, (name, values, top) in enumerate(SETS):
        x0, y0, w, h = 0.25 + 4.5 * k, 0.95, 4.1, 3.2
        c.arrow((x0, y0), (x0, y0 + h + 0.25), color="ink", width=0.8)
        c.segment((x0, y0), (x0 + w, y0), color="ink", width=0.8)
        pts = [(x0 + 0.28 + 0.51 * i, y0 + h * v / top) for i, v in enumerate(values)]
        c.path(pts, color="accent", width=1.1)
        for (x, y), s in zip(pts, NAMES, strict=True):
            c.circle((x, y), 0.07, color="accent", fill="accent", width=0.4)
            c.label((x, y0 - 0.35), rf"\strut\mathrm{{{s}}}", pos="center", size="footnotesize")
        c.text((x0 + 0.35, y0 + h + 0.2), name, pos="right", size="large")

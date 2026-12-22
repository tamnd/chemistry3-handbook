"""P1, Chapter 4, fig:nuc-gap-at-43. The strongest line of the second family of X-ray lines (moseley1914, Table II) around
the three places that he left empty. The ring is at the mean of the two neighbours, on the axis of roots."""

from _p1_04 import L_LINE, POS, root

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

HOLES = ((43, range(41, 47), "Mo", "Ru"), (61, range(58, 65), "Nd", "Sm"), (75, range(73, 79), "W", "Os"))


@figure("p1-04-gap-at-43", size=(FULL, 2.3), aspect="auto", panels=3, share=False, kind="graph",
        alt="Three short pieces of the graph of the square root of the frequency against the place. In each one the points "
            "climb by equal steps, and one place is empty: 43 between molybdenum and ruthenium, 61 between neodymium and "
            "samarium, 75 between tungsten and osmium. The step over the empty place is twice as high, and a ring marks "
            "where the missing point should be.")
def gaps(*panels):
    for c, (hole, places, before, after) in zip(panels, HOLES, strict=True):
        pts = [(z, root(L_LINE[z])) for z in places if z in L_LINE]
        ring = (root(L_LINE[hole - 1]) + root(L_LINE[hole + 1])) / 2
        y0, y1 = min(p[1] for p in pts) - 0.12, max(p[1] for p in pts) + 0.12
        pl.plot_frame(c, places[0] - 0.6, places[-1] + 0.6, y0, y1, x="", y="", xticks=tuple(places), yticks=())
        c.path(pts, color="muted", width=0.7)
        c.points(pts, color="ink", r=2.0)
        c.point((hole, ring), color=POS, r=3.0)
        c.point((hole, ring), color="white", r=1.9)
        c.text((hole, ring), "?", pos="above left", gap=3, color=POS)
        c.text((hole - 1, root(L_LINE[hole - 1])), before, pos="below right", gap=2)
        c.text((hole + 1, root(L_LINE[hole + 1])), after, pos="below right", gap=2)

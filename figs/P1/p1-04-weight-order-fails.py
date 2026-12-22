"""P1, Chapter 4, fig:nuc-weight-order-fails. The same six lines, first against the atomic weight of 1913 and then
against the place in the row (moseley1913, Table I; moseley1914, Table I)."""

from _p1_04 import K_LINE, PLATE, POS, SHIFT, STEP, root

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

SIX = ["Mn", "Fe", "Co", "Ni", "Cu", "Zn"]
assert PLATE["Ni"][3] < PLATE["Co"][3]


@figure("p1-04-weight-order-fails", size=(FULL, 2.5), aspect="auto", panels=2, share=False, kind="graph",
        alt="Two graphs with the same six points on the same upright axis. On the left the points stand over the atomic "
            "weight from 54 to 66: the path through manganese, iron, nickel, cobalt, copper and zinc goes up, then down "
            "from nickel at 58.68 to cobalt at 58.97, and up again. On the right they stand over the places 25 to 30, "
            "and all lie on one straight line.")
def weight_order(left, right):
    for c, x0, x1, ticks in ((left, 54, 66, (54, 58, 62, 66)), (right, 24.4, 30.6, (25, 26, 27, 28, 29, 30))):
        pl.plot_frame(c, x0, x1, 11.5, 15, x="", y="", xticks=ticks, yticks=(12, 13, 14, 15))
    y = {s: root(K_LINE[PLATE[s][0]]) for s in SIX}
    path = sorted((PLATE[s][3], y[s]) for s in SIX)
    left.path(path, color="muted", width=0.8)
    right.segment((24.6, STEP * (24.6 - SHIFT)), (30.4, STEP * (30.4 - SHIFT)), color="muted", width=0.8)
    for s in SIX:
        col = POS if s in ("Co", "Ni") else "ink"
        for c, x in ((left, PLATE[s][3]), (right, PLATE[s][0])):
            c.point((x, y[s]), color=col, r=2.2)
            side = "right" if (c is left and s == "Co") else "left" if (c is left and s == "Ni") else "right" if s == "Mn" else "above left"
            c.text((x, y[s]), s, pos=side, gap=3, color=col)
    left.caption = "by atomic weight"
    right.caption = "by place in the row"

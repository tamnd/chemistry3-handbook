"""A1, Chapter 14, fig:qua-small-change. The result of 50.0 mg when one condition moves: starch does not matter, waiting does. The numbers are invented."""

from _a1_14 import ANALYTE, PRODUCT, WRONG, page, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

LOSS = 0.32                                          # mg a minute, invented
assert round(5 * LOSS, 2) == 1.60


@figure("a1-14-small-change-small-matter", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Two graphs with the same height, found from 46 to 51 mg. Left, against the starch from half to three times the usual amount: the line stays at 50.0. Right, against the minutes in the open flask "
            "from 0 to 10: the line falls from 50.0 to 46.8.")
def change(c):
    page(c, FULL, 2.3)
    for x0, x1, xr, ticks, labels, curve, ink, head, under in (
            (1.1, 6.4, (0, 3), (0, 1, 2, 3), ("0", "1", "2", "3"), [(0.5, 50), (3, 50)], PRODUCT, "it does not care", "starch, times the usual"),
            (7.9, 13.0, (0, 10), (0, 5, 10), ("0", "5", "10"), [(0, 50), (10, 50 - 10 * LOSS)], WRONG, "it does", "minutes in the open flask")):
        f = ph.Frame(c, xr, (46, 51), box=(x0, 1.15, x1, 5.0))
        f.axes("", "", "", "", xticks=ticks, xticklabels=labels, yticks=(46, 48, 50), grid=True, over=0.15)
        c.curve(f.pts(*zip(*curve, strict=True)), color=ink, width=2.4)
        for t in ([0.5, 1, 2, 3] if xr[1] == 3 else [0, 2.5, 5, 7.5, 10]):
            v = 50 if xr[1] == 3 else 50 - LOSS * t
            c.circle(f(t, v), 0.1, n=20, fill=ANALYTE, color=None)
        words(c, ((x0 + x1) / 2, 5.5), head, colour=ink)
        words(c, (x1, 0.3), under, pos="left", colour="mutedtext")
    words(c, (1.25, 4.65), "found, mg", pos="right", colour="mutedtext")

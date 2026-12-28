"""T6, Chapter 3, fig:sel-table-of-choice. Three cases of the two orders, with the level of A that helps B and the vessel for it."""

from _t6 import A, BACK, FILL, GREY, LINE, TANK, TUBE, page, rect, tint, words
from _t6_03 import same
from _vessels import batch, tank, tube

from chb.figlib import FULL, figure


@figure("t6-03-table-of-choice", size=(FULL, 3.0), kind="drawing",
        alt="A table with three rows. The wanted reaction has the higher order: keep A high, take a tube or a batch. The wanted "
            "reaction has the lower order: keep A low, take a stirred tank, or feed A slowly. The orders are equal: no vessel "
            "helps, change the catalyst or the temperature.")
def views(c):
    page(c, FULL, 3.0)
    cols = (0.2, 4.2, 7.7)
    words(c, cols[0], 7.05, "the wanted reaction has", pos="right", gap=0, colour="mutedtext")
    words(c, cols[1] + 0.3, 7.05, "level of A", pos="right", gap=0, colour="mutedtext")
    words(c, cols[2], 7.05, "what to take", pos="right", gap=0, colour="mutedtext")
    rows = [("the higher order", "high", 0.92, TUBE), ("the lower order", "low", 0.18, TANK), ("the same order", "no say", None, GREY)]
    for k, (name, what, lev, ink) in enumerate(rows):
        y = 5.55 - 2.15 * k
        c.rounded_rect(0.05, y - 0.95, 13.4, y + 0.98, 0.15, color=ink, width=0.9, fill=tint(ink, 0.93), layer=BACK)
        words(c, cols[0], y, name, pos="right", gap=0)
        rect(c, 4.5, y - 0.65, 5.0, y + 0.65, colour=A, width=1.0)
        if lev:
            rect(c, 4.5, y - 0.65, 5.0, y - 0.65 + 1.3 * lev, colour=A, width=0, fill=tint(A, 0.45), layer=FILL)
        else:
            words(c, 4.75, y, "?", colour=A)
        words(c, 5.2, y, what, pos="right", gap=0, colour=A)
        if k == 0:
            tube(c, 8.0, y, length=1.7, h=0.55, left=lambda s: 1 - 0.6 * s, arrows=False)
            words(c, 10.0, y, ["a tube or a batch,", "a pure feed"], pos="right", gap=0, colour=ink)
        elif k == 1:
            tank(c, 8.85, y - 0.72, w=1.2, h=0.8, left=0.18, arrows=False, reach=0.25)
            words(c, 10.0, y, ["a stirred tank,", "a thin or slow feed"], pos="right", gap=0, colour=ink)
        else:
            words(c, 8.0, y, ["no vessel helps: change the", "catalyst or the temperature"], pos="right", gap=0, colour=LINE)

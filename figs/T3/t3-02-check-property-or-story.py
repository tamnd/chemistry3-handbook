"""T3, Chapter 2, fig:hzx-check-property-or-story. Four sentences about a pot of paint; a window opens."""

from _t3 import GONE, MAIN, MASS, WATER, arrow, page, words
from _t3_02 import WALL, rect, room, specks, table, tub
from chb.figlib import FULL, figure


@figure("t3-02-check-property-or-story", size=(FULL, 2.7), kind="drawing",
        alt="A room with an open pot of paint on a table. A window at the right is wide open, and an arrow of air goes through it. "
            "Four sentences stand beside it. a, it burns easily. b, it irritates the eyes. c, the air here holds 40 milligrams of "
            "its vapour in each cubic metre. d, it was made last year.")
def views(c):
    page(c, FULL, 2.7)
    room(c, 0.4, 0.5, 6.6, 6.3)
    table(c, 1.0, 3.6, 1.9, 1.35)
    tub(c, 2.3, 1.95, 1.2, 1.0, GONE)
    specks(c, 1.2, 3.2, 5.4, 5.8, 22, 3, r=0.06, apart=4)
    rect(c, 6.5, 2.9, 6.7, 5.0, "#FFFFFF", "#FFFFFF", 0.0, 1.0, layer=MAIN)
    c.path([(6.6, 5.0), (7.3, 5.5), (7.3, 3.4), (6.6, 2.9)], color=WALL, width=1.6, closed=True)
    arrow(c, [(5.0, 3.0), (6.4, 3.75), (8.0, 3.95)], colour=WATER)
    S = [("a", ["It burns easily."]), ("b", ["It irritates the eyes."]), ("c", ["The air here holds 40 mg", "of its vapour in each m³."]), ("d", ["It was made last year."])]
    for (k, t), y in zip(S, (6.0, 4.9, 3.0, 1.5), strict=True):
        words(c, 8.4, y + (0.2 if len(t) > 1 else 0), k, pos="right", colour=MASS)
        words(c, 8.9, y, t, pos="right")

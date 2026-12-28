"""T2, Chapter 4, fig:mfx-check-jump. The half of a profile in the air, for a gas with a ratio of 3; the half in the water is missing."""

from _t2 import BACK, GREY, MARK, MOLECULES, WATER, page, tint, words
from _t2_04 import ROOM, graph, rect

from chb.figlib import FULL, figure


@figure("t2-04-check-jump", size=(FULL, 2.6), kind="graph",
        alt="The concentration in the air falls along a straight line from 1.5 to 1.0 at the boundary. The part for the water is "
            "empty with a question mark. The scale goes up to 4.")
def views(c):
    page(c, FULL, 2.6)
    g = graph(c, (2.4, 1.3, 11.4, 5.8), (0, 2), (0, 4), [], [0, 1, 2, 3, 4], "", "concentration")
    rect(c, *g(0, 0), *g(1, 4), colour=None, fill=ROOM, k=0.92, width=0, layer=BACK)
    rect(c, *g(1, 0), *g(2, 4), colour=None, fill=WATER, k=0.85, width=0, layer=BACK)
    for v in (1, 2, 3, 4):
        c.segment(g(0, v), g(2, v), color=tint(GREY, 0.65), width=0.5, layer=BACK)
    c.segment(g(1, 0), g(1, 4), color=WATER, width=1.4)
    c.path([g(0, 1.5), g(1, 1.0)], color=MOLECULES, width=2.2)
    c.circle(g(1, 1.0), 0.09, fill=MOLECULES, color=MOLECULES, layer=MARK)
    words(c, *g(1.5, 2.5), "?")
    words(c, *g(0.5, -0.33), "film of air", colour=ROOM)
    words(c, *g(1.5, -0.33), "film of water", colour=WATER)
    c.text(g(0.5, 3.5), "$s = 3$", pos="center")

"""T2, Chapter 4, fig:mfx-profile-round-a-drop. The concentration of the vapour against the distance from the middle of the drop, and its slope at the surface."""

from _t2 import BACK, MOLECULES, SUGAR, WATER, page, says, tint, words
from _t2_04 import ROOM, graph

from chb.figlib import FULL, figure


@figure("t2-04-profile-round-a-drop", size=(FULL, 2.8), kind="graph",
        alt="The concentration falls from the surface of the drop like one over the distance. After four radii it is a quarter of "
            "the way above the room. A dashed line that continues the first slope reaches the room at a distance of two radii.")
def views(c):
    page(c, FULL, 2.8)
    g = graph(c, (2.2, 1.5, 9.6, 6.0), (0, 8), (0, 1), [0, 1, 2, 4, 6, 8], [], "distance from the middle, in radii of the drop", "")
    c.polygon([g(0, 0), g(1, 0), g(1, 1), g(0, 1)], color=None, fill=tint(WATER, 0.65), layer=BACK)
    words(c, *g(0.5, 0.5), "drop")
    c.segment(g(1, 0.2), g(8, 0.2), color=ROOM, width=1.0, dash="dashed")
    c.path([g(1 + 7 * k / 100, 0.2 + 0.7 / (1 + 7 * k / 100)) for k in range(101)], color=MOLECULES, width=2.0)
    c.segment(g(1, 0.9), g(2, 0.2), color=SUGAR, width=1.3, dash="dashed")
    c.arrow(g(1, 0.1), g(2, 0.1), color=SUGAR, width=0.9, both=True)
    words(c, *g(2.15, 0.1), "one radius: the coat", pos="right", colour=SUGAR)
    words(c, *g(3.0, 0.52), "the vapour", pos="right", colour=MOLECULES)
    c.text(g(-0.12, 0.9), r"$c_\mathrm{s}$", pos="left", gap=3)
    c.text(g(8.05, 0.2), r"$c_\infty$, the room", pos="right", gap=3, color=ROOM)
    says(c, 13.2, 0.4, "computed")

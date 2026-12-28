"""T2, Chapter 12, fig:mbr-map-of-ways. Seven ways to separate, the property that each one uses and the size of what it separates, for orientation."""

from _t2 import BACK, GREY, HEAT, MOLECULES, STILL, WATER, page, tint, words
from _t2_01 import graph, rect
from _t2_12 import CARBON, bed

from chb.figlib import FULL, figure


@figure("t2-12-map-of-ways", size=(FULL, 3.5), kind="graph",
        alt="Seven horizontal bars over an axis of size from 0.1 nanometres to 1 millimetre. Five bars lie at the small end, up to "
            "a few nanometres: boil and condense, wash, grow crystals, dense membrane, bed of grains. Settle or spin and filter lie "
            "at the large end, from about 0.1 micrometres. Beside each bar stands its property.")
def views(c):
    page(c, FULL, 3.5)
    g = graph(c, (4.0, 1.5, 12.7, 7.7), (-1, 6), (0, 7), [], [], "size of what is separated", "")
    for e, name in ((-1, "0.1 nm"), (0, "1 nm"), (1, ""), (2, ""), (3, "1 µm"), (4, ""), (5, ""), (6, "1 mm")):
        c.segment(g(e, 0), g(e, 7), color=tint(GREY, 0.75), width=0.5, layer=BACK)
        if name:
            words(c, g(e, 0)[0], 1.2, name)
    WAYS = [("boil and condense", -0.7, 0.0, "vapour pressure", HEAT), ("wash with a second liquid", -0.6, 0.7, "how well it dissolves", WATER),
            ("grow crystals", -0.6, 0.3, "one shape fits into the crystal", STILL), ("dense membrane", -0.6, 0.1, "dissolves in the skin and walks", STILL),
            ("bed of grains", -0.55, 0.6, "grip of the wall", MOLECULES), ("settle or spin", 1.7, 6.0, "density", CARBON), ("filter", 2.0, 6.0, "size of the grains", CARBON)]
    for i, (name, a, b, what, ink) in enumerate(WAYS):
        y = 6.5 - i
        rect(c, *g(a, y - 0.25), *g(b, y + 0.25), colour=ink, fill=ink, k=0.6)
        words(c, 3.85, g(0, y)[1], name, pos="left")
        if b < 2:
            words(c, g(b, 0)[0] + 0.15, g(0, y)[1], what, pos="right", colour=ink)
        else:
            words(c, g((a + b) / 2, 0)[0], g(0, y)[1], what)

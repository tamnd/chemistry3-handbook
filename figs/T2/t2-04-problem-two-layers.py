"""T2, Chapter 4, fig:mfx-problem-two-layers. A steady profile through two layers, for the problem two layers."""

from _t2 import BACK, GREY, MOLECULES, STILL, WATER, page, tint, words
from _t2_04 import graph, rect

from chb.figlib import FULL, figure


@figure("t2-04-problem-two-layers", size=(FULL, 2.5), kind="graph",
        alt="The concentration falls from 4 to 1 moles per cubic metre through the first millimetre, and from 1 to 0 through the "
            "second. Both parts are straight.")
def views(c):
    page(c, FULL, 2.5)
    g = graph(c, (3.0, 1.5, 10.8, 5.4), (0, 2), (0, 4), [0, 1, 2], [0, 1, 2, 3, 4], "place in mm", "concentration in mol/m³")
    rect(c, *g(0, 0), *g(1, 4), colour=None, fill=STILL, k=0.88, width=0, layer=BACK)
    rect(c, *g(1, 0), *g(2, 4), colour=None, fill=WATER, k=0.88, width=0, layer=BACK)
    for v in (1, 2, 3, 4):
        c.segment(g(0, v), g(2, v), color=tint(GREY, 0.65), width=0.5, layer=BACK)
    c.segment(g(1, 0), g(1, 4), color=GREY, width=0.9)
    c.path([g(0, 4), g(1, 1), g(2, 0)], color=MOLECULES, width=2.2)
    words(c, *g(0.7, 3.5), "layer A")
    words(c, *g(1.5, 3.5), "layer B")

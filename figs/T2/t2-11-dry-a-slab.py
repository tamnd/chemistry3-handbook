"""T2, Chapter 11, fig:scd-dry-a-slab. The water inside a slab that dries on its upper side only, at five moments in strong wind, a model
with one diffusion coefficient. On screen the interactive scd-dry-a-slab."""

from _t2 import BACK, WATER, page, says, words
from _t2_01 import graph, rect
from _t2_11 import SAND, slab
from chb.figlib import FULL, figure


@figure("t2-11-dry-a-slab", size=(FULL, 3.1), kind="graph",
        alt="Profiles of the water inside a slab. At the skin on the right the water falls at once to nearly zero. At the closed "
            "side on the left it stays at the start for a long time and falls only when half a clock has passed.")
def views(c):
    page(c, FULL, 3.1)
    g = graph(c, (1.6, 1.4, 9.4, 6.5), (0, 1), (0, 1.05), [], [0, 0.5, 1], "", "water that can still leave, as a share")
    rect(c, *g(0, 0), *g(1, 1.05), colour=None, fill=SAND, k=0.92, width=0, layer=BACK)
    words(c, g(0, 0)[0], 0.95, "closed side", pos="right")
    words(c, g(1, 0)[0], 0.95, "skin", pos="left")
    for clocks, name in ((0.02, "0.02"), (0.1, "0.1"), (0.4, "0.4"), (1.0, "1"), (2.0, "2")):
        c.path([g(i / 80, slab(i / 80, clocks, 30)) for i in range(81)], color=WATER, width=1.7)
        if clocks > 0.3:
            words(c, *g(0.05, slab(0.05, clocks, 30) + 0.05), name, pos="right", colour=WATER)
    words(c, *g(0.80, 0.98), "0.02", colour=WATER)
    words(c, *g(0.55, 0.9), "0.1", colour=WATER)
    words(c, 9.8, 5.6, ["The numbers are times,", "in clocks:"], pos="right")
    c.text((9.8, 4.7), "$t_L = L^2/2D$", pos="right")
    words(c, 9.8, 3.6, ["The skin is dry at once.", "The closed side waits."], pos="right", colour="mutedtext")
    says(c, 13.2, 0.3, "computed")

"""T2, Chapter 10, fig:abx-three-views-packing. The rings, the film of water with gas beside it, and the two profiles."""

from _t2 import BACK, GREY, MOLECULES, WATER, hatch, page, words
from _t2_10 import CLAY, PHI, UNIT, dots, graph, heap, left, profile, random, rect, ring, units

from chb.figlib import FULL, figure

P = profile(PHI, UNIT * units(PHI))


@figure("t2-10-three-views-packing", size=(FULL, 3.2), kind="three-views",
        alt="Three pictures side by side. Wet rings in a heap; a wall of a ring with a thin film of water and gas beside it, where "
            "molecules cross into the water; and a graph of the share in the gas and of the share that would agree with the water, "
            "against the height.")
def views(c):
    page(c, FULL, 3.2)
    rng = random.Random(11)
    words(c, 2.1, 7.6, "what you see")
    rect(c, 0.4, 1.6, 3.8, 6.9, colour=GREY, fill=GREY, k=0.95)
    heap(c, rng, 0.45, 1.65, 3.75, 6.85, r=0.42)
    words(c, 6.4, 7.6, "what the molecules do")
    hatch(c, 4.7, 1.6, 5.2, 6.9, colour=CLAY)
    rect(c, 5.2, 1.6, 6.3, 6.9, colour=None, fill=WATER, k=0.75, width=0, layer=BACK)
    rect(c, 6.3, 1.6, 8.3, 6.9, colour=None, fill=GREY, k=0.94, width=0, layer=BACK)
    c.segment((6.3, 1.6), (6.3, 6.9), color=WATER, width=1.4)
    gas = dots(c, rng, (6.75, 1.7, 8.2, 4.2), 9, apart=0.3) + dots(c, rng, (6.75, 4.3, 8.2, 6.8), 4, apart=0.3)
    dots(c, rng, (5.25, 1.7, 6.0, 4.0), 5, apart=0.25)
    dots(c, rng, (5.25, 4.5, 6.0, 6.8), 1, apart=0.25)
    c.arrow((5.62, 5.7), (5.62, 4.9), color=WATER, width=1.4)
    c.arrow((8.0, 3.7), (8.0, 4.8), color=GREY, width=1.4)
    for y in (2.2, 3.2, 4.15):
        c.arrow((6.75, y), (5.95, y), color=MOLECULES, width=1.2)
    words(c, 4.95, 1.25, "ring")
    words(c, 5.75, 1.25, "water", colour=WATER)
    words(c, 7.3, 1.25, "gas", colour=GREY)
    words(c, 11.1, 7.6, "what the graph shows")
    g = graph(c, (9.6, 1.6, 12.8, 6.5), (0, 2), (0, 4), [0, 1, 2], [0, 1, 2, 3, 4], r"share in percent", "", low=0.85)
    words(c, 9.25, 6.95, "height in m", pos="right")
    c.path([g(100 * y, z) for z, y, _ in P], color=MOLECULES, width=1.8)
    c.path([g(100 * s, z) for z, _, s in P], color=MOLECULES, width=1.4, dash="dashed")
    c.text(g(1.25, 1.35), "$y$", pos="right", gap=4, color=MOLECULES)
    c.text(g(0.35, 0.75), "$y^*$", pos="left", gap=2, color=MOLECULES)

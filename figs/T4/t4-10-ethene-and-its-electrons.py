"""T4, Chapter 10, fig:ole-ethene-and-its-electrons. Six atoms in one plane, and the cloud of the second pair above and below it."""

from _t4_10 import GOOD, GREY, METAL, W92, arrow, bead, figure, math, tint, words

H = 3.0


@figure("t4-10-ethene-and-its-electrons", size=(W92, H), kind="drawing",
        alt="Ethene seen from the side and a little from above. Two carbon atoms and four hydrogen atoms lie in one shaded plane. A cloud lies above the plane "
            "and one below it. An arrow from above meets the cloud, an arrow from the side meets a hydrogen atom.")
def views(c):
    w = 2.54 * W92
    c.view(0, w, 0, 2.54 * H)
    x, y = 5.7, 3.6
    p = lambda a, b: (x + 1.15 * a + 0.55 * b, y + 0.42 * b)                               # noqa: E731
    lobe = lambda s: [(x + 1.35 * math.cos(t * math.pi / 30), y + s * (0.95 + 0.62 * math.sin(t * math.pi / 30))) for t in range(60)]       # noqa: E731
    c.polygon(lobe(-1), fill=tint(GOOD, 0.75), color=GOOD, width=0.9)
    c.polygon([p(-2.6, -1.7), p(2.6, -1.7), p(2.6, 1.7), p(-2.6, 1.7)], fill=tint(GREY, 0.88), color=GREY, width=0.8, opacity=0.85)
    atoms = {"1": (-0.67, 0), "2": (0.67, 0), "a": (-1.55, 1.0), "b": (-1.55, -1.0), "c": (1.55, 1.0), "d": (1.55, -1.0)}
    for a, b in (("1", "a"), ("1", "b"), ("2", "c"), ("2", "d")):
        c.segment(p(*atoms[a]), p(*atoms[b]), color="ink", width=2.0)
    c.segment(p(*atoms["1"]), p(*atoms["2"]), color="ink", width=3.0)
    for n in "acbd":
        c.circle(p(*atoms[n]), 0.24, n=36, fill="#ffffff", color="ink", width=1.0, layer=3)
    for n in "12":
        bead(c, *p(*atoms[n]), 0.33, GREY)
    c.polygon(lobe(1), fill=tint(GOOD, 0.6), color=GOOD, width=0.9)
    arrow(c, [(x - 0.9, 6.9), (x - 0.3, 5.6)], colour=METAL, width=1.8)
    words(c, x - 1.05, 7.0, "from above: electrons first", pos="left", colour=METAL)
    arrow(c, [(11.7, 3.6), (9.55, 3.6)], colour=METAL, width=1.8)
    words(c, 9.35, 5.0, ["from the side:", "hydrogen atoms"], pos="right", colour=METAL)
    words(c, x + 1.55, 5.4, "cloud", pos="right", colour=GOOD)
    words(c, x + 1.55, 1.75, "cloud", pos="right", colour=GOOD)
    words(c, 0.55, 2.3, ["plane of", "six atoms"], pos="right", colour=GREY)

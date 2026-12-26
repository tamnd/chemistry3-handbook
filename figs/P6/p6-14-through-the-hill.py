"""P6, Chapter 14, fig:top-through-hill. The share that gets through a smooth hill, and how it raises the rate."""

from _p6_14 import curve, FULL, graph, GREY, LIGHT_STEP, log10, MANY, MARK, page, raised, SMALL, SMOOTH, sqrt, through, WAY, words

from chb.figlib import figure


@figure("p6-14-through-the-hill", size=(FULL, 3.1), kind="graph",
        alt="Left, the share from 0 to 1 against the energy up to 60 kilojoules per mole. A ball jumps from 0 to 1 at 36.8. The line "
        "of the light atom climbs softly and begins below the top, the one of twice the mass is steeper. Right, the factor on "
        "powers of ten falls from 12 at 300 kelvin to near 1 at 1500 kelvin.")
def f(c):
    page(c, FULL, 3.1)
    g = graph(c, (1.3, 1.35, 7.3, 6.2), (0, 60), (0, 1), range(0, 61, 20), (0, 0.5, 1), "energy in kJ/mol", "share that gets through")
    heavy = LIGHT_STEP / sqrt(2)
    c.path([g(0, 0), g(SMOOTH, 0), g(SMOOTH, 1), g(60, 1)], color=GREY, width=1.4, dash="dashed")
    curve(c, g, lambda e: float(through(e)), 0.01, 60, WAY, width=2.0)
    curve(c, g, lambda e: float(through(e, heavy)), 0.01, 60, MANY, width=1.6)
    words(c, *g(2, 0.62), "light atom", pos="right", size=SMALL, color=WAY)
    c.segment(g(19, 0.60), g(35.5, float(through(35.5)) + 0.01), color=WAY, width=0.6)
    words(c, *g(41, 0.30), "twice the mass", pos="right", size=SMALL, color=MANY)
    c.segment(g(41, 0.32), g(35.6, float(through(35.6, heavy))), color=MANY, width=0.6)
    words(c, *g(41, 0.12), "ball: dashed", pos="right", size=SMALL, color=GREY)
    h = graph(c, (9.0, 1.35, 13.0, 6.2), (200, 1600), (0, 1.3), (500, 1000, 1500), (0, 1), "$T$ in K", "factor in the rate", yticklabels=["1", "10"])
    curve(c, h, lambda t: log10(raised(t)), 300, 1500, WAY, width=2.0)
    for t, s in ((300, "12"), (1000, "1.26")):
        x, y = h(t, log10(raised(t)))
        c.circle((x, y), 0.08, color=WAY, fill="white", width=1.2, layer=MARK)
        words(c, x + 0.15, y + 0.25, s, pos="right", color=WAY)
    words(c, 13.0, 5.6, "computed", pos="left", size=SMALL, color=GREY)

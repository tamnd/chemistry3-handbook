"""T2, Chapter 3, fig:cdc-hand-meets-steel. The temperature in skin and steel after 0.1, 1 and 5 seconds of touch."""

from _t2_03 import BACK, FULL, GREY, HEAT, MARK, SKIN, STEEL, beside, boundary, degrees, figure, graph, hand, page, says, tint, words


@figure("t2-03-hand-meets-steel", size=(FULL, 3.1), kind="graph",
        alt="A graph of the temperature against the place. On the left skin with 33 degrees far inside, on the right steel with 20 degrees. "
            "Three curves for 0.1, 1 and 5 seconds go deeper and deeper, and all of them meet at the boundary at 21.4 degrees.")
def views(c):
    page(c, FULL, 3.1)
    tb = boundary("steel")
    g = graph(c, (1.2, 1.5, 12.9, 6.6), (-3, 9), (18, 35), [-3, 0, 3, 6, 9], [20, 25, 30, 33], "distance from the boundary in mm", "temperature in °C")
    a, b, d = g(-3, 18), g(0, 35), g(9, 18)
    c.polygon([a, g(0, 18), b, g(-3, 35)], fill=tint(SKIN, 0.8), color=None, width=0, layer=BACK)
    c.polygon([g(0, 18), d, g(9, 35), b], fill=tint(STEEL, 0.85), color=None, width=0, layer=BACK)
    for t, w, dash in ((0.1, 1.2, "dotted"), (1, 1.4, "dashed"), (5, 2.0, "solid")):
        c.path([g(-x / 50, beside(x / 50000, t, "skin", 33, tb)) for x in range(150, -1, -1)], color=HEAT, width=w, dash=dash)
        c.path([g(x / 50, beside(x / 50000, t, "steel", 20, tb)) for x in range(0, 451)], color=HEAT, width=w, dash=dash)
    c.circle(g(0, tb), 0.11, fill="ink", color="ink", width=0.6, layer=MARK)
    c.segment(g(0.12, tb + 0.4), g(1.3, 24.4), color=GREY, width=0.6)
    words(c, *g(1.35, 24.8), f"always {tb:.1f} °C at the boundary", pos="right")
    words(c, *g(-1.5, 34.1), "skin", colour=SKIN)
    words(c, *g(4.5, 34.1), "steel", colour=STEEL)
    for i, (t, w, dash) in enumerate((("0.1 s", 1.2, "dotted"), ("1 s", 1.4, "dashed"), ("5 s", 2.0, "solid"))):
        y = 32 - 1.6 * i
        c.segment(g(4.4, y), g(5.4, y), color=HEAT, width=w, dash=dash)
        words(c, *g(5.55, y), t + " after the touch", pos="right")
    says(c, 13.2, 0.25, "computed")

"""P6, Chapter 10, fig:vir-fit-hides. Three valleys and the B that they give."""

from _p6_10 import ENERGY, FACTOR, FULL, GREY, MANY, NINE, SMALL, graph, measured, page, well, words

from chb.figlib import figure


@figure("p6-10-what-a-fit-hides", size=(FULL, 2.9), kind="graph",
        alt="Left: three valleys with straight walls. One is narrow and 115 kelvin deep, one is 94 deep, and one is wide and "
            "77 deep. Right: the three curves of B against the temperature lie so close together that they look like one line "
            "through the nine dots.")
def fig(c):
    page(c, FULL, 2.9)
    three = (((0.2957, 1.6, 114.9), ENERGY, "solid"), ((0.3054, 1.7, 93.7), FACTOR, "dashed"), ((0.3134, 1.8, 77.5), MANY, "dotted"))
    g = graph(c, (1.5, 1.3, 6.3, 6.2), (0.25, 0.65), (-140, 60), (0.3, 0.4, 0.5, 0.6), (-100, -50, 0, 50), "distance $r$ / nm", "$u(r)/k$ / K")
    f = graph(c, (8.4, 1.3, 13.0, 6.2), (0, 750), (-200, 40), (0, 200, 400, 600), (-200, -100, 0), "temperature / K", "$B(T)$ / (cm³/mol)")
    c.segment(g(0.25, 0), g(0.65, 0), color=GREY, width=0.6)
    c.segment(f(0, 0), f(750, 0), color=GREY, width=0.6)
    for v, color, dash in three:
        c.path([g(v[0], 60), g(v[0], -v[2]), g(v[0] * v[1], -v[2]), g(v[0] * v[1], 0)], color=color, width=1.8, dash=dash)
        f.curve(lambda t: well(t, v), 95, 740, color=color, width=1.6, dash=dash)
        assert max(abs(well(t, v) - b) for t, b in NINE) < 3
    measured(c, [f(t, b) for t, b in NINE], r=0.08)
    for x, y, s, color in ((0.33, -127, "narrow and deep", ENERGY), (0.36, -104, "middle", FACTOR), (0.575, -30, "wide", MANY), (0.575, -50, "and flat", MANY)):
        words(c, *g(x, y), s, pos="right", size=SMALL, color=color)
    words(c, *f(250, -110), "three curves,", pos="right")
    words(c, *f(250, -132), "hard to tell apart", pos="right")

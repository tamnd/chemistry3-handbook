"""P6, Chapter 10, fig:vir-smooth-square. Two pair curves for argon, and the B of both."""

from _p6_10 import FACTOR, FULL, GREY, MANY, NINE, WELL, graph, measured, page, smooth, smooth_energy, well, words

from chb.figlib import figure


@figure("p6-10-smooth-or-square", size=(FULL, 2.7), kind="graph",
        alt="Left: the energy against the distance for the valley with straight walls, 93 kelvin deep from 0.307 to 0.522 "
            "nanometres, and for the smooth curve, 118 kelvin deep at 0.391. Right: both curves of B against the temperature "
            "lie almost on each other and on the nine dots.")
def fig(c):
    page(c, FULL, 2.7)
    g = graph(c, (1.5, 1.3, 6.1, 5.7), (0.25, 0.7), (-150, 250), (0.3, 0.4, 0.5, 0.6, 0.7), (-100, 0, 100, 200), "distance $r$ / nm", "$u(r)/k$ / K")
    c.segment(g(0.25, 0), g(0.7, 0), color=GREY, width=0.6)
    d, lam, e = WELL
    c.path([g(d, 250), g(d, -e), g(lam * d, -e), g(lam * d, 0), g(0.7, 0)], color=FACTOR, width=1.8)
    g.curve(smooth_energy, 0.3331, 0.7, color=MANY, width=1.8, dash="dashed")
    words(c, *g(0.36, 190), "smooth", pos="right", color=MANY)
    words(c, *g(0.535, -70), "straight", pos="right", color=FACTOR)
    f = graph(c, (8.4, 1.3, 13.0, 5.7), (0, 750), (-200, 40), (0, 200, 400, 600), (-200, -100, 0), "temperature / K", "$B(T)$ / (cm³/mol)")
    c.segment(f(0, 0), f(750, 0), color=GREY, width=0.6)
    f.curve(well, 95, 740, color=FACTOR, width=1.8)
    f.curve(smooth, 95, 740, color=MANY, width=1.8, dash="dashed", n=60)
    measured(c, [f(t, b) for t, b in NINE], r=0.08)
    words(c, *f(330, -100), "nearly one curve", pos="right")

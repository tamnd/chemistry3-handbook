"""P3, Chapter 5, fig:low-check-curve. The first measured points of a crystal, and four ways to go on to zero."""

from _p3_05 import ENTROPY, HEAT, MATTER, SOLID, WORK, YAXIS, C, curve, dot, draw, page, physics, top, words

from chb.figlib import FULL, figure


@figure("p3-05-check-continue-the-curve", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Heat capacity against temperature from 0 to 24 K with measured points from 14 K up. Four dashed lines go on to the left. A is straight and ends above zero. B bends and arrives flat at zero. C falls, then "
            "climbs again. D falls to zero at 9 K and stays there.")
def four(c):
    page(c, FULL, 3.0)
    f = physics.Frame(c, (0, 25), (0, 16), box=(1.7, 1.1, 13.0, 6.7))
    f.axes("", "", "", "", xticks=(0, 5, 10, 15, 20, 25), yticks=(0, 5, 10, 15))
    start = C(14.0)
    ways = (("A", MATTER, [(0, 2.6), (14, start)]),
            ("B", HEAT, curve(C, 0, 14)),
            ("C", WORK, curve(lambda T: start - 0.95 * (14 - T) + 0.0775 * (14 - T) ** 2, 0, 14)),
            ("D", ENTROPY, [*curve(lambda T: start * ((T - 9) / 5) ** 1.2, 9, 14)]))
    for (name, col, pts), dash in zip(ways, ("dash dot", "solid", "densely dashed", "dotted")):
        draw(c, f, pts, col, 1.7, dash)
    c.path([tuple(f(0, 0) + (0, 0.05)), tuple(f(9, 0) + (0, 0.05))], color=ENTROPY, width=2.4, dash="dotted")
    for T, cp, _ in SOLID:
        if 14 <= T <= 24:
            dot(c, f(T, cp), "ink", 0.09)
    words(c, *(f(1.2, 3.35)), "A", MATTER)
    words(c, *(f(6.4, 1.25)), "B", HEAT)
    words(c, *(f(1.2, 6.2)), "C", WORK)
    words(c, *(f(2.6, 0.85)), "D", ENTROPY)
    words(c, *(f(18.6, 9.0) + (0.3, -0.2)), "measured", pos="right")
    top(c, 7.3, YAXIS)
    words(c, 7.3, 0.35, "temperature in K")

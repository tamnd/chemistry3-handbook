"""P6, Chapter 10, fig:vir-summary. The road from the pair to the gas, and the way back."""

from _p6_10 import (ENERGY, FACTOR, FULL, GREY, MANY, NINE, SMALL, SMOOTH, WAY, area, arrow, f_smooth, graph, hole_and_hill,
                    measured, page, smooth_energy, well, words)

from chb.figlib import figure


@figure("p6-10-summary-hole-and-hill", size=(FULL, 2.9), kind="story",
        alt="Four small graphs in a row with arrows between them. First the energy of the pair with a wall and a valley. Then "
            "the factor less one with a hole and a hill. Then the two areas of the curve times r squared. Last B against the "
            "temperature, which rises from below zero to a little above. A dashed arrow under them leads from the last to the "
            "first, with the words a fit.")
def fig(c):
    page(c, FULL, 2.9)
    names = ("energy", "factor less one", "two areas", "$B(T)$")
    for i, name in enumerate(names):
        x = 0.4 + 3.35 * i
        words(c, x + 1.3, 6.5, name)
        if i == 3:
            f = graph(c, (x, 2.6, x + 2.6, 5.7), (0, 750), (-200, 40), (), (), "", "")
            c.segment(f(0, 0), f(750, 0), color=GREY, width=0.7)
            f.curve(well, 95, 740, color=FACTOR, width=1.7)
            measured(c, [f(t, b) for t, b in NINE], r=0.06)
            words(c, x + 1.3, 2.25, "temperature", size=SMALL)
        else:
            f = graph(c, (x, 2.6, x + 2.6, 5.7), (0.0 if i == 2 else 0.2, 0.8), ((-200, 400), (-1.2, 0.8), (-0.11, 0.1))[i], (), (), "", "")
            c.segment(f(f.xr[0], 0), f(0.8, 0), color=GREY, width=0.7)
            if i == 0:
                f.curve(smooth_energy, 0.3262, 0.8, color=ENERGY, width=1.7)
            elif i == 1:
                area(c, f, lambda r: f_smooth(r, 300), 0.2, SMOOTH[0], False, 0.12)
                area(c, f, lambda r: f_smooth(r, 300), SMOOTH[0], 0.8, True)
                f.curve(lambda r: f_smooth(r, 300), 0.2, 0.8, color=FACTOR, width=1.7, n=400)
            else:
                hole_and_hill(c, f, 300, 0.8, width=1.7, step=0.12)
            words(c, x + 1.3, 2.25, "distance", size=SMALL)
            arrow(c, (x + 2.72, 4.3), (x + 3.22, 4.3), color=WAY, width=1.6)
    c.path([(11.75, 1.95), (11.75, 1.1), (1.7, 1.1), (1.7, 1.95)], color=MANY, width=1.4, dash="dashed", arrow="->")
    words(c, 6.7, 0.65, "the way back is a fit: many valleys give nearly the same $B(T)$", color=MANY)

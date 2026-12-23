"""P3, Chapter 11, fig:osm-phi. The osmotic coefficient of table salt at 25 degrees, from Pitzer, Peiper and Busey 1984."""

from _p3_11 import BRINE, dot, draw, graph, page, words

from chb.figlib import WIDE, figure

ROWS = [(0.1, 0.933), (0.25, 0.922), (0.5, 0.922), (0.75, 0.928), (1, 0.935), (2, 0.984), (3, 1.045), (4, 1.114), (5, 1.190), (6, 1.272)]      # the table at 1 bar


@figure("p3-11-osmotic-coefficient-of-salt", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="Osmotic coefficient of table salt at 25 degrees against molality from 0 to 6. It starts at 1, falls quickly to 0.92 at 0.4, rises, passes 1 at about 2.3 and reaches 1.27 at 6 moles in a kilogram.")
def phi(c):
    page(c, WIDE, 2.9)
    f = graph(c, (0, 6.2), (0.85, 1.3), (1.3, 1.25, 10.4, 6.45), [0, 1, 2, 3, 4, 5, 6], [0.9, 1.0, 1.1, 1.2, 1.3], "moles of salt in 1 kg of water", r"$\varphi$", left=0.9)
    draw(c, f, [(0, 1), (6.2, 1)], "muted", 1.0, "dashed")
    # near zero the coefficient falls with the root of the strength, from 1
    thin = [(m, 1 - 0.3915 * m ** 0.5 / (1 + 1.2 * m ** 0.5) + (0.933 - 1 + 0.3915 * 0.1 ** 0.5 / (1 + 1.2 * 0.1 ** 0.5)) * m / 0.1) for m in (0, 0.0005, 0.002, 0.005, 0.01, 0.02, 0.04, 0.07)]
    pts = [tuple(f(*p)) for p in thin + ROWS]
    c.path(pts, color=BRINE, width=1.9, smooth=True)
    for p in ROWS:
        dot(c, f(*p), BRINE, 0.075)
    cross = 2 + (1 - 0.984) / (1.045 - 0.984)
    assert round(cross, 1) == 2.3
    words(c, *f(4.4, 0.975), "whole ions that do not notice each other", "mutedtext", size="footnotesize")
    words(c, *f(1.45, 0.905), "ions hold each other", BRINE, pos="right", size="footnotesize")
    words(c, *f(4.35, 1.19), "ions hold the water", BRINE, pos="left", size="footnotesize")

"""P6, Chapter 8, fig:qui-recall. Copper below 5 kelvin, drawn so that a third power is a straight line."""

from _p6_08 import COPPER, COPPER_EDGE, CUBE, FACTOR, FULL, GAMMA, MANY, SMALL, WAY, curve, dots, graph, page, words

from chb.figlib import figure


@figure("p6-08-recall-t-cubed", size=(FULL, 2.8), kind="graph",
        alt="The square of the temperature from 0 to 25, the heat divided by the temperature from 0 to 2. Five dots of copper lie on a "
        "straight line from 0.695 at 0 to 1.89 at 25.")
def f(c):
    page(c, FULL, 2.8)
    slope = 1000 * CUBE / COPPER_EDGE**3
    g = graph(c, (1.4, 1.35, 12.7, 6.15), (0, 26), (0, 2.2), [0, 1, 4, 9, 16, 25], [0, 0.5, 1, 1.5, 2], "$T^2$ in K$^2$", "$C_p/T$ in mJ/(K$^2$ mol)")
    curve(c, g, lambda u: 1000 * GAMMA + slope * u, 0, 26, FACTOR, width=1.8)
    points = [(t * t, 1000 * q / t) for t, q in COPPER if t <= 5]
    assert len(points) == 5 and all(abs(q - 1000 * GAMMA - slope * u) < 0.012 for u, q in points)
    dots(c, g, points, r=0.09)
    c.segment(g(0, 0), g(0, 1000 * GAMMA), color=MANY, width=3.0)
    words(c, *g(0.5, 0.3), "the electrons: 0.695", pos="right", color=MANY)
    c.path(
        [g(10, 1000 * GAMMA + 10 * slope), g(20, 1000 * GAMMA + 10 * slope), g(20, 1000 * GAMMA + 20 * slope)], color=WAY, width=1.0, dash="dashed"
    )
    words(c, *g(20.4, 1.36), "slope: the atoms", pos="right", color=WAY)
    words(c, *g(24.6, 2.0), "5 K", pos="left", size=SMALL)
    words(c, *g(1.2, 0.98), "1 K", pos="center", size=SMALL)

"""B1, Chapter 7, fig:enz-check-changed. Three claims about an enzyme beside the reaction in water, for a check question. Drawn, not measured."""

from _b1 import STRUT, page
from _b1_07 import GREY, frame, way
from chb.figlib import FULL, figure

WATER = [(0, 0), (1.55, 80), (3.1, -10)]
CLAIMS = {"a": [(0, 0), (1.55, 80), (3.1, -40)], "b": [(0, 0), (1.55, 45), (3.1, -10)], "c": [(0, -30), (1.55, 80), (3.1, -10)]}


@figure("b1-07-check-what-changed", size=(FULL, 1.85), kind="graph",
        alt="Three small profiles, each with the grey curve of the reaction in water. Curve a follows the grey curve to the top and ends lower. Curve b "
            "begins and ends with the grey curve and has a lower top. Curve c begins lower than the grey curve and then goes over the same top.")
def draw(c):
    page(c, FULL, 1.85)
    for k, (name, stations) in enumerate(CLAIMS.items()):
        x = 0.35 + 4.4 * k
        def at(a, e, x=x):
            return x + 0.35 + a, 1.75 + 0.024 * e
        frame(c, x, 0.55, 4.0, 3.6, words=False)
        c.path(way(WATER, at), color=GREY, width=2.6)
        c.path(way(stations, at), color="ink", width=1.6, dash="dashed")
        c.label((x + 0.35, 4.35), name, pos="center")
        c.text((x + 2.0, 0.2), STRUT + "way of the reaction", color="mutedtext")
    c.text((0.95, 4.35), STRUT + "energy", pos="right", color="mutedtext", gap=0)

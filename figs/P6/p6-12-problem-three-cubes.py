"""P6, Chapter 12, fig:ups-three-cubes. How often a cube of water has which temperature, for three edges."""

from _p6_12 import ENERGY, FULL, MANY, WAY, bell, cube_wobble, graph, page, words

from chb.figlib import figure


@figure("p6-12-problem-three-cubes", size=(FULL, 2.7), kind="graph",
        alt="Three bells of one height around 25 degrees. A is very wide and reaches beyond 20 and 30 degrees, B is about one degree "
        "wide, C is a thin line.")
def f(c):
    page(c, FULL, 2.7)
    g = graph(c, (1.2, 1.35, 13.0, 5.8), (15, 35), (0, 1.12), range(15, 36, 5), [], "temperature in °C", "how often")
    for name, edge, color, dash, at in (("A", 3e-9, WAY, None, (28.6, 0.62)), ("B", 1e-8, MANY, "dashed", (25.75, 0.86)),
                                        ("C", 3e-8, ENERGY, None, (24.75, 1.04))):
        s = cube_wobble(edge)
        lo, hi = max(15, 25 - 5 * s), min(35, 25 + 5 * s)
        pts = [g(x, bell(x, 25, s)) for x in (lo + (hi - lo) * i / 200 for i in range(201))]
        c.path(pts, color=color, width=2.0, **({"dash": dash} if dash else {}))
        words(c, *g(*at), name, pos="left" if name == "C" else "right", color=color)

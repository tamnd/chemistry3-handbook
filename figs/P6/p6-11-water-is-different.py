"""P6, Chapter 11, fig:rdf-water. Water and argon with the first peak at one, and a molecule with four neighbours."""

from _p6_11 import (ARGON, ENERGY, FILL, FULL, GREY, MANY, MARK, SMALL, WARM, WATER, WAY, cos, graph, hypot, one, page, sin,
                    through, tint, words)

from chb.figlib import figure


@figure("p6-11-water-is-different", size=(FULL, 3.0), kind="graph",
        alt="Left: two curves against the distance over that of the first peak. Both have the first peak at 1. Argon, dashed, "
            "has a wide peak and its second hill at 1.92. Water has a narrower peak and its second hill at 1.62, where argon "
            "has none. Right: one water molecule in the middle with four others around it at the corners of a tetrahedron, "
            "joined by dotted lines; the angle 109.5 degrees is marked.")
def fig(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.1, 1.35, 8.0, 6.7), (0.6, 2.8), (0, 3.5), (1, 1.5, 2, 2.5), (0, 1, 2, 3), "distance over the one of the first peak", "$g(r)$")
    one(c, f, "")
    through(c, f, [(x / 0.364, v) for x, v in ARGON], color=MANY, width=1.5, dash="dashed")
    through(c, f, [(x / 0.280, v) for x, v in WATER[WARM] if x > 0.243], color=WAY, width=1.8)
    assert (round(0.454 / 0.280, 2), round(0.699 / 0.364, 2)) == (1.62, 1.92)
    words(c, f(1.62, 0)[0], f(0, 1.5)[1], "water", color=WAY)
    words(c, f(1.98, 0)[0], f(0, 1.62)[1], "argon", color=MANY, pos="right")
    x, y = 10.95, 4.0
    ends = [(x - 0.05, y + 1.85), (x - 1.75, y - 0.55), (x + 0.65, y - 1.75), (x + 1.75, y - 0.25)]
    def mol(q, a, b, r=0.36):
        for u, v in (a, b):
            z = hypot(u, v)
            c.circle((q[0] + 0.4 * u / z, q[1] + 0.4 * v / z), 0.17, color=GREY, width=0.7, fill="white", layer=FILL)
        c.circle(q, r, color=WAY, width=0.9, fill=tint(WAY, 0.45), layer=MARK)
    for q in ends:
        c.segment((x, y), q, color=GREY, width=1.1, dash="dotted")
    mol((x, y), (-0.05, 1), (-1.75, -0.55))
    mol(ends[0], (-1, 0.55), (1, 0.55), 0.32)
    mol(ends[1], (-1, 0.5), (-0.4, -1), 0.32)
    mol(ends[2], (-0.65, 1.75), (1, -0.35), 0.32)
    mol(ends[3], (-1.75, 0.25), (0.6, 1), 0.32)
    c.path([(x + 0.72 * cos(t), y + 0.72 * sin(t)) for t in [1.6 + i * (3.45 - 1.6) / 20 for i in range(21)]], color=ENERGY, width=1.1)
    words(c, x - 0.75, y + 0.95, "109.5°", pos="left", color=ENERGY)
    words(c, x, 1.2, "four neighbours, drawn", size=SMALL)

"""O3, Chapter 13: where the hill is enough."""

import math

from _o3_13 import INK, Graph, balls, computed, lines, page, words
from chb.figlib import FULL, figure


@figure("o3-13-where-the-hill-is-enough", size=(FULL, 2.65), aspect="auto", kind="graph",
        alt="A graph with a logarithmic axis for time from 0.1 ps to 10 ms, against the height of the way out from 0 to 60 "
            "kJ/mol. A straight line rises from 0.16 ps to 5 ms. A shaded band lies between 1 and 10 ps. Points: 5 kJ/mol 1.2 ps, "
            "10 kJ/mol 9 ps, 20 kJ/mol 0.5 ns, 40 kJ/mol 1.6 microseconds.")
def where_the_hill_is_enough(c):
    page(c, FULL, 2.65)
    g = Graph(c, (0, 62), (-13, -2), (2.0, 1.25, 7.6, 4.7), range(0, 61, 10), [(1e-12, "1 ps"), (1e-9, "1 ns"), (1e-6, "1 µs"), (1e-3, "1 ms")],
              "height of the lowest way out, kJ/mol", "time in the valley at 25 °C", log=True)
    stay = lambda h: 1 / (6.2124e12 * math.exp(-h / (balls.R * 298.15)))
    assert abs(stay(20) - 5.1e-10) < 1e-11 and abs(stay(40) - 1.64e-6) < 1e-8
    c.path([g(0, 1e-12), g(62, 1e-12), g(62, 1e-11), g(0, 1e-11)], closed=True, color=None, fill="#F6E3C5", layer=0)
    c.path([g(0, stay(0)), g(61, stay(61))], color=INK, width=1.7)
    for h, t in ((5, "1.2 ps"), (10, "9 ps"), (20, "0.5 ns"), (40, "1.6 µs")):
        p = g(h, stay(h))
        computed(c, *p, r=0.09)
        words(c, p[0] + 0.25, p[1] - 0.16, t, pos="right")
    lines(c, 11.55, g(0, 3.2e-12)[1], ["energy is shared:", "memory is possible"], "#8A5A14")
    lines(c, 11.55, g(0, 1e-7)[1], ["forgotten:", "the hill is enough"], "#0F6868")

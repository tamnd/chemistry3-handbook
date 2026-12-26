"""P6, Chapter 9, fig:lef-stairs. The entropy that heat has brought into a mole of water, up to steam at 1 bar."""

from _p6_09 import (
    FROM_HEATS,
    FULL,
    GREY,
    HEATS,
    ICE,
    LINES,
    MANY,
    MARK,
    RISE,
    SMALL,
    STORE,
    arrow,
    graph,
    log,
    page,
    words,
)
from chb.figlib import figure


@figure("p6-09-stairs-of-water", size=(FULL, 3.0), kind="graph",
        alt="Temperature from 0 to 320 kelvin, entropy from 0 to 230 joules per kelvin and mole. A curve rises from zero to 37.95 at 273 "
            "kelvin. A jump of 21.99 to 59.94. A short rise to 66.53 at 298 kelvin. A jump of 147.61 to 214.14, and an arrow down by "
            "28.70 to 185.44. A ring round the zero at 0 kelvin with the words: nobody measured this.")
def f(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.6, 1.35, 9.6, 6.7), (0, 320), (0, 230), [0, 50, 100, 150, 200, 250, 300], [0, 50, 100, 150, 200], "$T$ / K",
              "entropy brought in, J/(K mol)")
    s1 = ICE + LINES[1]
    s2 = s1 + LINES[2]
    s3 = s2 + LINES[3]
    assert (round(s1, 2), round(s2, 2), round(s3, 2), round(s3 + LINES[4], 2)) == (59.94, 66.53, 214.14, FROM_HEATS)
    c.path([g(t, s * ICE / RISE[-1][1]) for t, s in RISE], color=HEATS, width=2.0)
    c.path([g(273.15, ICE), g(273.15, s1)], color=HEATS, width=2.0)
    c.path([g(t, s1 + 75.29 * log(t / 273.15)) for t in (273.15, 280, 290, 298.15)], color=HEATS, width=2.0)
    c.path([g(298.15, s2), g(298.15, s3)], color=HEATS, width=2.0)
    a, b = g(298.15, s3), g(298.15, FROM_HEATS)
    arrow(c, (a[0] + 0.25, a[1]), (b[0] + 0.25, b[1]), color=STORE, width=1.5)
    c.circle(b, 0.09, color=HEATS, fill=HEATS, width=0.5, layer=MARK)
    c.segment((a[0], a[1]), (a[0] + 0.3, a[1]), color=GREY, width=0.6)
    x = 10.0
    words(c, x, g(0, 222)[1], "pressed to 1 bar: $-$28.70", pos="right", size=SMALL, color=STORE)
    words(c, x, g(0, 186)[1], r"\textbf{185.44}", pos="right", color=HEATS)
    words(c, x, g(0, 140)[1], "becomes steam: 147.61", pos="right", size=SMALL, color=HEATS)
    words(c, x, g(0, 63)[1], "water gets warm: 6.59", pos="right", size=SMALL, color=HEATS)
    words(c, x, g(0, 45)[1], "ice melts: 21.99", pos="right", size=SMALL, color=HEATS)
    c.segment((g(273.15, 47)), (x - 0.05, g(0, 45)[1]), color=GREY, width=0.4)
    words(c, *g(120, 45), "the ice gets warm: 37.95", size=SMALL, color=HEATS)
    c.circle(g(0, 0), 0.17, color=MANY, width=1.6, layer=MARK)
    words(c, *g(22, 80), "Nobody measured this zero.", pos="right", color=MANY)
    c.segment(g(20, 74), (g(0, 0)[0] + 0.1, g(0, 0)[1] + 0.22), color=MANY, width=0.8)

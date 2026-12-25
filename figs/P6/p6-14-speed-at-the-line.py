"""P6, Chapter 14, fig:top-speed-at-line. The speeds in the gas and the speeds of those who cross."""

from _p6_14 import DALTON, FULL, GREY, K_B, ROOM, SMALL, WAY, curve, exp, graph, page, pi, sqrt, words

from chb.figlib import figure


@figure("p6-14-speed-at-the-line", size=(FULL, 2.8), kind="graph",
        alt="Two curves over the speed from 0 to 1200 metres in a second. The dashed one starts at its highest place at zero and "
        "falls. The solid one starts at zero, is highest at 297 and falls.")
def f(c):
    page(c, FULL, 2.8)
    s = sqrt(K_B * ROOM / (28.014 * DALTON))
    gas = lambda v: 1000 * sqrt(2 / pi) / s * exp(-(v**2) / (2 * s * s))
    through_line = lambda v: 1000 * v / s**2 * exp(-(v**2) / (2 * s * s))
    for f in (gas, through_line):
        assert abs(sum(f(0.5 + i) for i in range(3000)) / 1000 - 1) < 1e-3
    g = graph(c, (1.0, 1.35, 12.9, 6.1), (0, 1200), (0, 3), range(0, 1201, 200), [], "speed towards the wall in m/s", "share for each step of speed")
    curve(c, g, gas, 0, 1200, GREY, width=1.8, dash="dashed")
    curve(c, g, through_line, 0, 1200, WAY, width=2.2)
    words(c, *g(150, 2.62), "in the gas, to the right", pos="right", color=GREY)
    words(c, *g(420, 1.80), "over the line", pos="right", color=WAY)
    c.segment(g(s, 0), g(s, through_line(s)), color=WAY, width=0.7, dash="dashed")
    assert round(s) == 297
    words(c, *g(s + 15, 0.22), "297", pos="right", size=SMALL, color=WAY)
    words(c, *g(1190, 2.6), "nitrogen, 25 °C, computed", pos="left", size=SMALL, color=GREY)

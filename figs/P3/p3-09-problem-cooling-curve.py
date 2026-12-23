"""P3, Chapter 9, fig:ice-problem-cooling. Two walks on the map of water, and empty axes for the curves of cooling."""

import math

from _p3_09 import HEAT, ICE, LINES, STEAM, WATER, WORK, draw, graph, ice_vapour, page, words

from chb.figlib import FULL, figure


@figure("p3-09-problem-cooling-curve", size=(FULL, 3.1), aspect="auto", kind="phase-map",
        alt="Left: the map of water from minus 30 to 130 degrees with two arrows to the left. Walk A at 1 atmosphere crosses two lines. Walk B at 0.003 bar crosses one line. Right: empty axes, temperature against lost heat from 0 to 60 kilojoules.")
def walks(c):
    page(c, FULL, 3.1)
    f = graph(c, (-30, 130), (-4, 1), (1.4, 1.15, 7.0, 6.8), (-20, 0, 20, 40, 60, 80, 100, 120), (-4, -3, -2, -1, 0, 1), "temperature in °C", "pressure in bar", left=1.25, yticklabels=("0.0001", "0.001", "0.01", "0.1", "1", "10"), xticklabels=("−20", "0", "", "40", "", "80", "", "120"))
    sub = [(t, math.log10(ice_vapour(t + 273.15) / 1e5)) for t in [-30 + 0.5 * k for k in range(61)] + [0.01]]
    draw(c, f, sub, "ink", 2.2)
    draw(c, f, [(r[0] - 273.15, math.log10(r[1])) for r in LINES["water"] if r[0] - 273.15 <= 130], "ink", 2.2)
    draw(c, f, [sub[-1], (0, 1)], "ink", 2.2)
    a, b = math.log10(1.01325), math.log10(0.003)
    c.arrow(tuple(f(120, a)), tuple(f(-20, a)), color=HEAT, width=2.2)
    c.arrow(tuple(f(120, b)), tuple(f(-20, b)), color=WORK, width=2.2)
    words(c, *f(30, a - 0.33), "walk A", HEAT, size="small")
    words(c, *f(108, b - 0.3), "walk B", WORK, size="small")
    words(c, *f(-15, 0.6), "ice", ICE, size="small")
    words(c, *f(45, 0.6), "water", WATER, size="small")
    words(c, *f(60, -3.4), "vapour", STEAM, size="small")
    graph(c, (0, 60), (-20, 120), (8.6, 1.15, 13.1, 6.8), (0, 20, 40, 60), (-20, 0, 20, 40, 60, 80, 100, 120), "lost heat in kJ/mol", "temperature in °C", left=1.1)

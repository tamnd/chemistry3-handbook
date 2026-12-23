"""P3, Chapter 9, fig:ice-vapour-line. The vapour pressure of water from 0 to 150 degrees."""

from _p3_09 import GAS, LIQUID, STEAM, WATER, curve, dot, draw, graph, page, vapour, words

from chb.figlib import FULL, figure


@figure("p3-09-vapour-line-of-water", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A curve that climbs slowly at first and then steeply: 0.03 bar at 25 degrees, 1.01 bar at 100 degrees and 4.8 bar at 150 degrees. Liquid is above it and vapour below it.")
def line(c):
    page(c, FULL, 3.1)
    f = graph(c, (0, 150), (0, 5), (1.2, 1.15, 12.6, 7.1), (0, 25, 50, 75, 100, 125, 150), (0, 1, 2, 3, 4, 5), "temperature in °C", "pressure in bar", left=1.05)
    pts = [(t, vapour(t + 273.15)) for t, _ in curve(lambda t: 0, 0.02, 150, 300)]
    at = [tuple(f(*p)) for p in pts]
    c.path([tuple(f(0, 5)), *at, tuple(f(150, 5))], closed=True, fill=LIQUID, color=None)
    c.path([tuple(f(0, 0)), *at, tuple(f(150, 0))], closed=True, fill=GAS, color=None)
    draw(c, f, [(0, 1.01325), (100, 1.01325)], "muted", 1.0, "dashed")
    draw(c, f, [(100, 0), (100, 1.01325)], "muted", 1.0, "dashed")
    draw(c, f, pts, "ink", 2.6)
    dot(c, f(99.97, vapour(373.12)), "ink", 0.1)
    assert abs(vapour(373.12) - 1.013) < 0.002 and round(vapour(423.15), 1) == 4.8, vapour(423.15)
    words(c, *f(50, 3.2), "liquid", WATER, size="normalsize")
    words(c, *f(130, 0.7), "vapour", STEAM, size="normalsize")
    words(c, *f(3, 1.25), "1 atm, the air at the sea", "mutedtext", pos="right")
    words(c, *f(103, 0.85), "100 °C", pos="right")

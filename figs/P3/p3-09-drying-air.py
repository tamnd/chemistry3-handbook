"""P3, Chapter 9, fig:ice-dew. Air of 25 degrees with 60 percent humidity cools until it meets the vapour line."""

from _p3_09 import GAS, HEAT, ICE, LIQUID, STEAM, WATER, boiling, curve, dot, draw, graph, page, vapour, words

from chb.figlib import FULL, figure


@figure("p3-09-drying-air", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The vapour line of water from 5 to 35 degrees. A walk starts at 25 degrees and 0.0190 bar below the line and goes left at the same pressure until it meets the line at 16.7 degrees, the dew point.")
def dew(c):
    page(c, FULL, 3.0)
    full = vapour(298.15)
    p = 0.6 * full
    t = boiling(p) - 273.15
    assert round(full, 4) == 0.0317 and round(p, 4) == 0.0190 and round(t, 1) == 16.7, (full, p, t)
    f = graph(c, (5, 35), (0, 0.05), (1.45, 1.15, 12.6, 6.8), (5, 10, 15, 20, 25, 30, 35), (0, 0.01, 0.02, 0.03, 0.04, 0.05), "temperature in °C", "pressure of the water vapour in bar", left=1.35,
              yticklabels=("0", "0.01", "0.02", "0.03", "0.04", "0.05"))
    pts = [q for q in curve(lambda u: vapour(u + 273.15), 5, 35) if q[1] <= 0.05]
    at = [tuple(f(*q)) for q in pts]
    end = pts[-1][0]
    c.path([tuple(f(5, 0.05)), *at, tuple(f(end, 0.05))], closed=True, fill=LIQUID, color=None)
    c.path([tuple(f(5, 0)), *at, tuple(f(35, 0.05)), tuple(f(35, 0))], closed=True, fill=GAS, color=None)
    draw(c, f, pts, "ink", 2.4)
    c.path([tuple(f(25, 0)), tuple(f(25, p))], color="muted", width=0.9, dash="dashed")
    c.path([tuple(f(t, 0)), tuple(f(t, p))], color="muted", width=0.9, dash="dashed")
    c.arrow(tuple(f(25, p)), tuple(f(t + 0.35, p)), color=ICE, width=2.4)
    c.arrow(tuple(f(25, p + 0.0008)), tuple(f(25, full - 0.0006)), color=HEAT, width=1.0, both=True)
    dot(c, f(25, p), "ink", 0.1)
    dot(c, f(t, p), "ink", 0.1)
    dot(c, f(25, full), "ink", 0.08, True)
    words(c, *f(25.4, p - 0.0015), "0.0190 bar", pos="right")
    words(c, *f(25.4, 0.0262), r"room for 0.0127 bar more", HEAT, pos="right")
    words(c, *f(t - 0.4, 0.0215), "dew point 16.7 °C", ICE, pos="left")
    words(c, *f(9, 0.038), "liquid", WATER)
    words(c, *f(31, 0.008), "vapour", STEAM)

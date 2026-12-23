"""P3, Chapter 8, fig:fug-liquid-air. The ways of Pictet and Cailletet to liquid oxygen on a map of temperature and pressure."""

import math

from _p3_08 import HEAT, LIQUID, WORK, boils, dot, grey, line, page, physics, tint, words

from chb.figlib import FULL, figure

W = 0.95 * FULL
OXYGEN = (154.6, 50.4, 0.0, 0.022)
L10 = math.log10


@figure("p3-08-liquid-air", size=(W, 3.1), aspect="auto", kind="graph",
        alt="Temperature from -180 to 40 degrees and pressure from 1 to 1000 bar on a scale of powers. The curve of boiling of oxygen ends at -119 degrees and 50 bar. The way of Pictet goes left to -140 "
            "degrees and then up to 324 bar. The way of Cailletet goes to -29 degrees, up to 304 bar, and then dashed down to the left, over the critical point, into the field of the liquid.")
def ways(c):
    page(c, W, 3.1)
    f = physics.Frame(c, (-180, 40), (0, 3), box=(1.2, 1.1, 12.2, 7.0))
    f.axes("", "", "", "", xticks=(-180, -140, -100, -60, -20, 20), xticklabels=["$-180$", "$-140$", "$-100$", "$-60$", "$-20$", "20"], yticks=(0, 1, 2, 3), yticklabels=["1", "10", "100", "1000"])
    curve = [(-180.0 + k * 61.0 / 40, L10(boils(OXYGEN, 93.15 + k * 61.0 / 40)[0])) for k in range(41)]
    end = (OXYGEN[0] - 273.15, L10(OXYGEN[1]))
    assert round(end[0]) == -119
    c.path([tuple(f(*q)) for q in [*curve, end, (end[0], 3), (-180, 3)]], closed=True, fill=tint(LIQUID, 0.7), color=None)
    line(c, f, [*curve, end], "ink", 1.8)
    dot(c, f(*end), "ink", 0.1)
    def way(pts, col, dash="solid"):
        q = [tuple(f(*p)) for p in pts]
        c.path(q, color=col, width=2.0, dash=dash)
        d = math.dist(q[-2], q[-1])
        c.arrow(tuple(q[-1][i] - 0.05 * (q[-1][i] - q[-2][i]) / d for i in (0, 1)), q[-1], color=col, width=2.0)
    start = (18, 0.12)
    way([start, (-140, 0.12)], WORK)
    way([(-140, 0.12), (-140, L10(320 * 1.01325))], WORK)
    way([(18, 0.24), (-29, 0.24)], HEAT)
    way([(-29, 0.24), (-29, L10(300 * 1.01325))], HEAT)
    down = []                                   # an ideal gas of two atoms that does work without heat, only to have a direction
    for k in range(60):
        p = 304 * 0.95 ** k
        T = 244.15 * (p / 304) ** (2 / 7) - 273.15
        down.append((T, L10(p)))
        if T < end[0] and p < 1.02 * boils(OXYGEN, T + 273.15)[0] or T < -148:
            break
    q = [tuple(f(*p)) for p in down]
    c.path(q, color=HEAT, width=2.0, dash="dashed")
    c.arrow(q[-3], q[-1], color=HEAT, width=2.0)
    words(c, f(-140, 0)[0] + 0.15, f(0, 0.75)[1], "Pictet", WORK, pos="right")
    words(c, f(-29, 0)[0] + 0.15, f(0, 1.2)[1], "Cailletet", HEAT, pos="right")
    words(c, f(*end)[0] + 0.2, f(*end)[1] - 0.15, "critical point", pos="right")
    words(c, *f(-160, 2.75), "liquid", "ink")
    grey(c, 0.1, 7.45, "pressure in bar", pos="right")
    words(c, 6.7, 0.35, "temperature in °C")

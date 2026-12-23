"""P3, Chapter 8, fig:fug-area. The integral of (pV/(RT) - 1)/p for carbon dioxide at 320 K, and phi. The moving figure is
interactive/fugacity-area."""

import math

from _p3_08 import COL, LINES, WORK, R, dot, line, look, LOW, measured, page, physics, tint, words

from chb.figlib import FULL, figure

T, P = 320, 50


@figure("p3-08-fugacity-area", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Two graphs against pressure from 0 to 100 bar. Above, a curve below zero goes from -3.9 to -6.3 thousandths for each bar, and the area between it and zero is filled up to 50 "
            "bar. Below, phi falls from 1 to 0.62, with a point at 50 bar and 0.81.")
def area(c):
    page(c, FULL, 3.6)
    a = physics.Frame(c, (0, 100), (-7, 0), box=(1.5, 5.0, 10.9, 8.2))
    b = physics.Frame(c, (0, 100), (0.5, 1.0), box=(1.5, 1.1, 10.9, 3.9))
    a.axes("", "", "", "", xticks=(0, 25, 50, 75, 100), xticklabels=[""] * 5, yticks=(-6, -4, -2, 0))
    b.axes("", "", "", "", xticks=(0, 25, 50, 75, 100), yticks=(0.6, 0.8, 1.0), yticklabels=["0.6", "0.8", "1.0"])
    g = [(0, 1000 * look(LOW["CO2"], T) / 1000 / (R * T))] + [(p, 1000 * (p * v / (R * T) - 1) / p) for p, v, _ in LINES["CO2", T]]
    part = [q for q in g if q[0] <= P]
    s = sum((q[0] - p[0]) * (p[1] + q[1]) / 2 for p, q in zip(part, part[1:])) / 1000
    assert round(s, 3) == -0.211 and round(math.exp(s), 2) == 0.81, s
    assert (round(g[0][1], 1), round(g[-1][1], 1)) == (-3.9, -6.3)
    c.path([tuple(a(0, 0))] + [tuple(a(*q)) for q in part] + [tuple(a(P, 0))], closed=True, fill=tint(WORK, 0.75), color=None)
    c.segment(tuple(a(0, 0)), tuple(a(100, 0)), color="ink", width=0.9)
    line(c, a, g, COL["CO2"], 2.0)
    words(c, *a(26, -2.0), "area $-0.211$", WORK)
    rows = [(p, q) for p, _, q in measured("CO2", T)]
    line(c, b, rows, COL["CO2"], 2.0)
    y = dict(rows)[P]
    c.segment(tuple(a(P, 0)), tuple(b(P, y)), color=WORK, width=1.0, dash="dashed")
    dot(c, b(P, y), WORK, 0.11)
    words(c, b(P, y)[0] + 0.2, b(P, y)[1] + 0.3, r"$\phi = \mathrm{e}^{-0.211} = 0.81$", WORK, pos="right")
    words(c, 0.1, 8.75, r"$(pV_\mathrm{m}/(RT) - 1)/p$ \strut in 0.001 for each bar", "mutedtext", pos="right")
    words(c, 0.1, 4.4, r"$\phi$", "mutedtext", pos="right")
    words(c, 6.2, 0.35, "pressure in bar")

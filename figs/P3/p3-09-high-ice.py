"""P3, Chapter 9, fig:ice-high. The melting line of water up to 1 GPa."""

import csv

from _p3_09 import ICE, LIQUID, SOLID, WATER, dot, draw, graph, melting, melting_dense, page, words

from chb.figlib import FULL, figure

with open("data/P3/vapour-lines/extract/ice-triple-points.csv", encoding="utf-8") as _f:
    DOTS = [(float(r["T_K"]) - 273.15, float(r["p_MPa"])) for r in csv.DictReader(_f)]


@figure("p3-09-high-ice", size=(FULL, 3.2), aspect="auto", kind="phase-map",
        alt="Pressure up to 1000 megapascals against temperature. The melting line of common ice goes left from 0 to minus 22 degrees at 209 megapascals. From there it turns back to the right, over minus 17 degrees at 350, to 0 degrees at 632 and on to 27 degrees at 1000.")
def high(c):
    page(c, FULL, 3.2)
    f = graph(c, (-30, 30), (0, 1000), (1.55, 1.15, 12.9, 7.35), (-30, -20, -10, 0, 10, 20, 30), (0, 200, 400, 600, 800, 1000), "temperature in °C", "pressure in MPa", left=1.45)
    one = [(T - 273.15, melting(T) / 1e6) for T in [273.15 - (273.15 - 251.165) * k / 60 for k in range(61)]]
    a, b, d, e = DOTS
    assert abs(one[-1][1] - a[1]) < 0.5
    dense = [(T, melting_dense(T + 273.15) / 1e6) for T in [a[0] + (27.3 - a[0]) * k / 200 for k in range(201)] + [b[0], d[0]]]
    dense = [q for q in sorted(dense) if q[1] <= 1000]
    assert 26.5 < dense[-1][0] < 27.4 and e[1] == 2216, dense[-1]
    last = (dense[-1][0], 1000)
    line = [*one, *dense, last]
    P = lambda pts: [tuple(f(*q)) for q in pts]
    c.path(P([(-30, 0), *line, (-30, 1000)]), closed=True, fill=SOLID, color=None)
    c.path(P([*line, (30, 1000), (30, 0)]), closed=True, fill=LIQUID, color=None)
    draw(c, f, one, "ink", 2.6)
    draw(c, f, [*dense, last], "ink", 2.6)
    for p in (a, b, d):
        dot(c, f(*p), "ink", 0.12)
    words(c, *f(14, 260), "water", WATER, size="normalsize")
    words(c, *f(-16, 90), "ice Ih", ICE)
    words(c, *f(-24.2, 280), "ice III", ICE)
    words(c, *f(-18, 490), "ice V", ICE)
    words(c, *f(-8, 800), "ice VI", ICE)
    words(c, *f(-19.4, 235), "−22 °C, 209 MPa", pos="right", size="footnotesize")
    words(c, *f(-15.4, 340), "−17 °C, 350 MPa", pos="right", size="footnotesize")
    words(c, *f(2.0, 600), "0 °C, 632 MPa", pos="right", size="footnotesize")

"""P3, Chapter 9, fig:ice-map. The phase diagram of water with the number of freedoms in a field, on a line and at the corner."""

import math

from _p3_09 import GAS, ICE, LINES, LIQUID, SOLID, STEAM, WATER, draw, dot, fluid, graph, ice_vapour, melting, page, words

from chb.figlib import FULL, figure


def log(p):
    return math.log10(p)


@figure("p3-09-phase-map-freedom", size=(FULL, 3.6), aspect="auto", kind="phase-map",
        alt="Pressure on a logarithmic axis against temperature from 180 to 700 kelvin. Ice at the left, water in the middle at high pressure, vapour at the right and below. Three lines meet at 273.16 kelvin and 0.0061 bar. "
            "The line of the vapour ends at the critical point. Two freedoms stand in each field, one on a line and none at the corner.")
def water_map(c):
    page(c, FULL, 3.6)
    f = graph(c, (180, 700), (-5, 3.3), (1.55, 1.15, 12.9, 8.35), (200, 300, 400, 500, 600, 700), (-4, -2, 0, 2), "temperature in K", "pressure in bar", left=1.45, yticklabels=("0.0001", "0.01", "1", "100"))
    sub = [(T, log(ice_vapour(T) / 1e5)) for T in [200 + (273.16 - 200) * k / 60 for k in range(61)]]
    sub = [q for q in sub if q[1] >= -5]
    fus = [(T, log(melting(T) / 1e5)) for T in [273.16 - 0.002 - 21.9 * (k / 60) ** 3 for k in range(61)]]
    fus = [(273.16, sub[-1][1])] + [q for q in fus if q[1] < 3.3]
    vap = [(r[0], log(r[1])) for r in LINES["water"]] + [(647.10, log(220.64))]
    assert abs(sub[-1][1] - vap[0][1]) < 0.01, (sub[-1], vap[0])
    end = fus[-1]
    P = lambda pts: [tuple(f(*q)) for q in pts]
    c.path(P([(180, -5), *sub, *fus[1:], (end[0], 3.3), (180, 3.3)]), closed=True, fill=SOLID, color=None)
    c.path(P([*vap, (647.1, 3.3), (end[0], 3.3), *fus[::-1]]), closed=True, fill=LIQUID, color=None)
    c.path(P([(sub[0][0], -5), *sub, *vap, (647.1, 3.3), (700, 3.3), (700, -5)]), closed=True, fill=GAS, color=None)
    fluid(c, f, 560, 700, vap, 3.3, vap[-1][1])
    draw(c, f, [(180, log(1.01325)), (700, log(1.01325))], "muted", 0.9, "dashed")
    for pts in (sub, fus, vap):
        draw(c, f, pts, "ink", 2.4)
    dot(c, f(273.16, sub[-1][1]), "ink", 0.13)
    dot(c, f(647.1, log(220.64)), "ink", 0.11, True)
    words(c, *f(228, 1.6), "ice", ICE, size="normalsize")
    words(c, *f(228, 1.05), "2 freedoms", ICE, size="footnotesize")
    words(c, *f(390, 1.9), "water", WATER, size="normalsize")
    words(c, *f(390, 1.35), "2 freedoms", WATER, size="footnotesize")
    words(c, *f(540, -2.2), "vapour", STEAM, size="normalsize")
    words(c, *f(540, -2.75), "2 freedoms", STEAM, size="footnotesize")
    words(c, *f(292, -2.45), "corner: no freedom", pos="right")
    words(c, *f(292, -3.0), "273.16 K, 0.0061 bar", "mutedtext", pos="right", size="footnotesize")
    words(c, *f(452, 0.55), "on a line: 1 freedom", pos="right")
    words(c, *f(638, 2.75), "critical point", pos="left")
    words(c, *f(695, -0.25), "1 atm", "mutedtext", pos="left", size="footnotesize")

"""P3, Chapter 9, fig:ice-dry-ice. The phase diagram of carbon dioxide with the line of 1 bar and the state of a steel bottle."""

import csv
import math

from _p3_09 import GAS, ICE, LINES, LIQUID, SOLID, STEAM, WATER, WORK, dot, draw, fluid, graph, page, vapour, words

from chb.figlib import FULL, figure

with open("data/P3/vapour-lines/extract/formulas.csv", encoding="utf-8") as _f:
    A, B, C = next(tuple(float(r[k]) for k in "ABC") for r in csv.DictReader(_f) if (r["substance"], r["phase"]) == ("carbon-dioxide", "solid"))
T3, P3 = 216.58, 5.185
TC, PC = 304.13, 73.77


def solid(T):
    return A - B / (T + C)


@figure("p3-09-dry-ice", size=(FULL, 3.3), aspect="auto", kind="phase-map",
        alt="Pressure on a logarithmic axis against temperature from 160 to 330 kelvin for carbon dioxide. The corner lies at 216.6 kelvin and 5.2 bar, over the dashed line of 1 bar. That line crosses only the border between solid and gas, at minus 78 degrees. "
            "A steel bottle at 20 degrees stands on the line between liquid and gas at 57 bar.")
def dry(c):
    page(c, FULL, 3.3)
    f = graph(c, (160, 330), (-1.2, 2.6), (1.4, 1.15, 12.9, 7.6), (160, 200, 240, 280, 320), (-1, 0, 1, 2), "temperature in K", "pressure in bar", left=1.25, yticklabels=("0.1", "1", "10", "100"))
    t3 = math.log10(P3)
    sub = [(T, solid(T)) for T in [160 + 1.0 * k for k in range(49)] if solid(T) >= -1.2]
    sub.append((T3, t3))
    vap = [(T3, t3)] + [(r[0], math.log10(r[1])) for r in LINES["carbon-dioxide"]] + [(TC, math.log10(PC))]
    P = lambda pts: [tuple(f(*q)) for q in pts]
    c.path(P([(160, -1.2), (sub[0][0], -1.2), *sub, (T3 + 3, 2.6), (160, 2.6)]), closed=True, fill=SOLID, color=None)
    c.path(P([*vap, (TC, 2.6), (T3 + 3, 2.6)]), closed=True, fill=LIQUID, color=None)
    c.path(P([(sub[0][0], -1.2), *sub, *vap[1:], (TC, 2.6), (330, 2.6), (330, -1.2)]), closed=True, fill=GAS, color=None)
    fluid(c, f, 280, 330, vap, 2.6, vap[-1][1])
    draw(c, f, [(160, 0), (330, 0)], WORK, 1.2, "dashed")
    draw(c, f, sub, "ink", 2.4)
    draw(c, f, vap, "ink", 2.4)
    draw(c, f, [(T3, t3), (T3 + 3, 2.6)], "ink", 1.2, "dashed")
    Ts = B / A - C
    assert abs(Ts - 273.15 + 78.4) < 0.4, Ts - 273.15
    dot(c, f(T3, t3), "ink", 0.13)
    dot(c, f(TC, math.log10(PC)), "ink", 0.1, True)
    dot(c, f(Ts, 0), WORK, 0.11)
    p20 = vapour(293.15, "carbon-dioxide")
    assert 56 < p20 < 58, p20
    dot(c, f(293.15, math.log10(p20)), WATER, 0.11)
    words(c, *f(181, 1.7), "solid", ICE, size="normalsize")
    words(c, *f(252, 2.1), "liquid", WATER, size="normalsize")
    words(c, *f(290, 0.6), "gas", STEAM, size="normalsize")
    words(c, *f(Ts + 3, -0.25), "−78 °C at 1 bar: solid to gas", WORK, pos="right")
    words(c, *f(T3 + 3, 0.5), "corner, 5.2 bar", pos="right")
    words(c, *f(295.5, 1.52), "steel bottle", WATER, pos="right")
    words(c, *f(295.5, 1.24), "20 °C, 57 bar", WATER, pos="right", size="footnotesize")

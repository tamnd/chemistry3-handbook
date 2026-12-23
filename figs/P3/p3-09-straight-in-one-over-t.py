"""P3, Chapter 9, fig:ice-one-over-t. The logarithm of the vapour pressure of water, ethanol and ammonia against 1/T."""

import csv
import math

from _p3_09 import LINES, MATTER, WATER, WORK, dot, draw, graph, page, words

from chb.figlib import FULL, figure

with open("data/P3/vapour-lines/extract/formulas.csv", encoding="utf-8") as _f:
    E = {(r["substance"], r["phase"]): [float(r[k]) for k in ("A", "B", "C", "T_low_K", "T_high_K")] for r in csv.DictReader(_f)}["ethanol", "liquid"]


@figure("p3-09-straight-in-one-over-t", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Three nearly straight lines that fall to the right, on a logarithmic scale of pressure against 1000 kelvin over temperature. Ammonia crosses the line of 1 atmosphere at minus 33 degrees, ethanol at 78 degrees and water at 100 degrees.")
def straight(c):
    page(c, FULL, 3.4)
    f = graph(c, (2.2, 5.0), (-2, 1.6), (1.4, 1.15, 11.6, 7.1), (2.5, 3.0, 3.5, 4.0, 4.5, 5.0), (-2, -1, 0, 1), "1000 K divided by the temperature", "pressure in bar", left=1.25, up=0.85,
              yticklabels=("0.01", "0.1", "1", "10"), xticklabels=("2.5", "3.0", "3.5", "4.0", "4.5", "5.0"))
    for t in (150, 100, 50, 0, -33, -70):
        x = f(1000 / (t + 273.15), 1.6)
        c.segment((x[0], x[1]), (x[0], x[1] + 0.12), color="ink", width=0.8)
        words(c, x[0], x[1] + 0.35, f"${t}$ °C" if t < 0 else f"{t} °C", size="footnotesize")
    y1 = math.log10(1.01325)
    draw(c, f, [(2.2, y1), (5.0, y1)], "muted", 1.0, "dashed")
    lines = {}
    for name in ("water", "ammonia"):
        lines[name] = [(1000 / r[0], math.log10(r[1])) for r in LINES[name]]
    lines["ethanol"] = [(1000 / T, E[0] - E[1] / (T + E[2])) for T in [E[3] + (E[4] - E[3]) * k / 40 for k in range(41)]]
    for name, col, dash, at in (("water", WATER, "solid", (3.38, -1.75)), ("ethanol", MATTER, "dashed", (3.13, -0.3)), ("ammonia", WORK, "dash dot", (4.0, 0.55))):
        pts = sorted(p for p in lines[name] if -2 <= p[1] <= 1.6 and 2.2 <= p[0] <= 5.0)
        draw(c, f, pts, col, 2.4, dash)
        for (a, u), (b, v) in zip(pts, pts[1:]):
            if u >= y1 > v:
                x = a + (b - a) * (u - y1) / (u - v)
                dot(c, f(x, y1), col, 0.1)
                t = 1000 / x - 273.15
                assert abs(t - {"water": 100, "ethanol": 78.3, "ammonia": -33.3}[name]) < 0.6, (name, t)
        words(c, *f(*at), name, col, pos="right" if name != "water" else "left")
    words(c, *f(4.98, 0.16), "1 atm", "mutedtext", pos="left")

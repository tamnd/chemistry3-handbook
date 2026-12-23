"""P3, Chapter 9, fig:ice-cold-water. The vapour pressures of ice and of cold water below 0 degrees, computed, with the readings in Findlay's table."""

import csv
import math

from _p3_09 import ICE, R, WATER, WORK, curve, dot, draw, gap, graph, ice_vapour, page, words

from chb.figlib import FULL, figure

MMHG = 133.322
OLD = {"water": [], "ice": []}
with open("data/P3/vapour-lines/extract/findlay-1904.csv", encoding="utf-8") as _f:
    for _r in csv.DictReader(_f):
        for _k in OLD:
            if _r["what"] == f"vapour pressure of {_k}":
                OLD[_k].append((float(_r["t_C"]), float(_r["value"])))


def ice(t): return ice_vapour(t + 273.15) / MMHG
def cold(t): return ice(t) * math.exp(gap(t + 273.15) / (R * (t + 273.15)))


@figure("p3-09-cold-water-waits", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Vapour pressure in millimetres of mercury from minus 20 to 0 degrees. The line of cold water runs above the line of ice, and they meet at 0 degrees at 4.6. Old readings lie on both lines. An arrow at minus 10 degrees goes from the line of water down to that of ice.")
def waits(c):
    page(c, FULL, 3.2)
    assert round(cold(-10) / ice(-10), 3) == 1.102 and round(cold(-20) / ice(-20), 3) == 1.216, cold(-10) / ice(-10)
    f = graph(c, (-20, 1), (0, 5), (1.2, 1.15, 12.6, 7.35), (-20, -15, -10, -5, 0), (0, 1, 2, 3, 4, 5), "temperature in °C", "vapour pressure in mmHg", left=1.05)
    draw(c, f, curve(ice, -20, 0), ICE, 2.2)
    draw(c, f, curve(cold, -20, 0), WATER, 2.2, "dashed")
    for name, col, hollow in (("water", WATER, True), ("ice", ICE, False)):
        for p in OLD[name]:
            dot(c, f(*p), col, 0.09, hollow)
    words(c, *f(-12.4, 2.55), "cold water", WATER, pos="left")
    words(c, *f(-8.6, 1.75), "ice", ICE, pos="right")
    # the closed box with the two dishes
    c.path([(2.1, 4.35), (7.0, 4.35), (7.0, 7.0), (2.1, 7.0)], closed=True, fill="white", color="ink", width=1.4)
    for x, col, name in ((3.2, WATER, "water"), (5.9, ICE, "ice")):
        c.path([(x - 0.7, 5.1), (x - 0.6, 4.6), (x + 0.6, 4.6), (x + 0.7, 5.1)], closed=True, fill=col, opacity=0.35, color=col, width=1.0)
        words(c, x, 4.82, name, col, size="footnotesize")
    c.path([(3.2, 5.35), (3.6, 6.1), (4.55, 6.35), (5.5, 6.1), (5.9, 5.35)], color=WORK, width=1.8, smooth=True, arrow="->")
    words(c, 4.55, 6.68, "−10 °C", "mutedtext", size="footnotesize")
    a, b = f(-10, cold(-10)), f(-10, ice(-10))
    c.arrow((a[0], a[1] + 0.75), (a[0], b[1] + 0.06), color=WORK, width=1.6)

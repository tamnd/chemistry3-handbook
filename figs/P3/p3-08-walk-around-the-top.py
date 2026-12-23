"""P3, Chapter 8, fig:fug-walk. From gas to liquid through the flat piece and over the top."""

import math

from _p3_08 import CRITICAL, DOME, HEAT, LIQUID, WORK, boil, co2, dot, grey, page, physics, rect, room, tint, words

from chb.figlib import FULL, figure

L10 = math.log10


@figure("p3-08-walk-around-the-top", size=(FULL, 3.4), aspect="auto", kind="graph",
        alt="Pressure against volume of carbon dioxide on a scale of powers, with the dome. The blue way at 21 degrees goes from the gas at 50 bar through the dome at 59 bar to "
            "the liquid. The red way goes to larger volume, then up along 50 degrees to 150 bar, and left to the same liquid. Four tubes show no border on it.")
def walk(c):
    page(c, FULL, 3.4)
    f = physics.Frame(c, (L10(0.045), L10(0.55)), (35, 165), box=(1.1, 1.1, 9.0, 8.0))
    f.axes("", "", "", "", xticks=[L10(v) for v in (0.05, 0.1, 0.2, 0.5)], xticklabels=["0.05", "0.1", "0.2", "0.5"], yticks=(50, 100, 150))
    low = [r for r in DOME if r[1] >= 35]
    left, right = [(r[2], r[1]) for r in low if r[2] >= 0.045], [(r[3], r[1]) for r in low if r[3] <= 0.55]
    pts = [tuple(f(L10(v), p)) for v, p in [(left[0][0], 35), *left, *right[::-1], (right[0][0], 35)]]
    c.path(pts, closed=True, fill=tint(LIQUID, 0.55), color=None)
    c.path(pts[1:-1], color="ink", width=1.0, dash="dashed")
    cold, hot = 294.15, 323.15
    p, vl, vg = boil(cold)
    assert 58.5 < p < 59.5
    va, vb, vc, vd = room(50, cold), room(50, hot), room(150, hot), room(150, cold, True)
    def steps(a, b, T, n=60):
        return [tuple(f(L10(v), co2(v, T))) for v in (a * (b / a) ** (k / n) for k in range(n + 1))]
    short = [*steps(va, vg * 1.0001, cold), tuple(f(L10(vl), p)), *steps(vl * 0.9999, vd, cold)]
    long = [tuple(f(L10(va), 50)), *steps(vb, vc, hot), tuple(f(L10(vd), 150))]
    c.path(short, color=WORK, width=2.0)
    c.path(long, color=HEAT, width=2.0)
    for path, i in ((short, 30), (long, 28)):
        c.arrow(path[i], path[i + 2], color=WORK if path is short else HEAT, width=2.0)
    m = f(L10(0.11), p)
    c.arrow(tuple(m), (m[0] - 0.15, m[1]), color=WORK, width=2.0)
    q = f(L10(0.056), 150)
    c.arrow(tuple(q), (q[0] - 0.12, q[1]), color=HEAT, width=2.0)
    a, z = f(L10(va), 50), f(L10(vd), 150)
    dot(c, a, "ink", 0.1)
    dot(c, z, "ink", 0.1)
    words(c, a[0] - 0.05, a[1] - 0.42, "start")
    words(c, z[0] + 0.1, z[1] + 0.4, "end")
    words(c, *(f(L10(0.09), 53)), "21 °C", WORK)
    words(c, *(f(L10(0.15), 113)), "50 °C", HEAT)
    grey(c, 0.1, 8.42, "pressure in bar", pos="right")
    words(c, 5.0, 0.35, "volume of one mole in L")
    # what the tube shows
    def view(x, y, parts, border):
        rect(c, x, y, x + 0.62, y + 1.75, "white", "ink", 0.8)
        h = y
        for share, col in parts:
            rect(c, x, h, x + 0.62, h + 1.75 * share, col, None)
            h += 1.75 * share
        if border:
            c.segment((x, y + 1.75 * parts[0][0]), (x + 0.62, y + 1.75 * parts[0][0]), color="ink", width=1.0)
        rect(c, x, y, x + 0.62, y + 1.75, None, "ink", 0.8)
    thin, dense = tint(LIQUID, 0.85), LIQUID
    for y, name, col, row in ((5.0, "over the top", HEAT, (0.86, 0.62, 0.3, 0.0)), (1.5, "through the dome", WORK, (0.86, None, None, 0.0))):
        words(c, 11.3, y + 2.15, name, col)
        for k, t in enumerate(row):
            x = 9.75 + 0.88 * k
            if t is None:
                s = (0.25, 0.7)[k - 1]
                view(x, y, [(s, dense), (1 - s, thin)], True)
            else:
                view(x, y, [(1.0, tint(LIQUID, t) if t else dense)], False)
    words(c, 11.3, 0.9, "what the tube shows", "mutedtext")
    assert CRITICAL["CO2"][0] < hot

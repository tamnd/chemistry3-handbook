"""A1, Chapter 7, fig:edt-triangle. The plus charges of forty rivers in a triangle: calcium, magnesium, sodium with potassium."""

import math

from _a1_07 import ANALYTE, CA, GREY, MG, SALT, STRUT, TITRANT, dot, page, rivers

from chb.figlib import FULL, figure

SIDE, X0, Y0 = 8.2, 2.6, 0.95
H = SIDE * math.sqrt(3) / 2
NAMED = {"Pecos": (9.0, 6.0), "Danube": (4.1, 6.0), "Jordan": (2.7, 1.6), "La Plata": (10.75, 2.55), "Derwent": (3.6, 3.35), "Bengo": (10.1, 3.6)}
ROWS = [(r["river"], 2 * r["ca"], 2 * r["mg"], r["na"]) for r in rivers()]
SHARE = [(n, *(100 * v / (a + b + d) for v in (a, b, d))) for n, a, b, d in ROWS]
assert sum(ca > 50 for _, ca, _, _ in SHARE) == 22 and sum(ca > 70 for _, ca, _, _ in SHARE) == 6


def at(ca, mg, na):
    """Calcium is the upper corner, magnesium the left one, sodium with potassium the right one."""
    t = ca + mg + na
    return X0 + SIDE * (na + ca / 2) / t, Y0 + H * ca / t


@figure("a1-07-labels-in-triangle", size=(FULL, 3.55), aspect="auto", kind="graph",
        alt="A triangle with calcium at the top, magnesium at the lower left and sodium with potassium at the lower right. In 22 of the forty rivers calcium has more than half of the plus charges. "
            "The Pecos and the Danube lie high. The Derwent and the Bengo lie near the middle. The Jordan and the La Plata lie on the side of sodium. No river lies near the corner of magnesium.")
def triangle(c):
    page(c, FULL, 3.55)
    for k in (20, 40, 60, 80):
        for a, b, colour in ((at(k, 100 - k, 0), at(k, 0, 100 - k), CA), (at(0, k, 100 - k), at(100 - k, k, 0), MG), (at(0, 100 - k, k), at(100 - k, 0, k), SALT)):
            c.segment(a, b, color=colour, width=0.5)
        p = at(k, 0, 100 - k)
        c.text((p[0] + 0.2, p[1] + 0.05), str(k), pos="right", gap=0, color=CA)
        p = at(100 - k, k, 0)
        c.text((p[0] - 0.2, p[1] + 0.05), str(k), pos="left", gap=0, color=MG)
        p = at(0, 100 - k, k)
        c.text((p[0], p[1] - 0.28), str(k), color=SALT)
    c.polygon([at(1, 0, 0), at(0, 1, 0), at(0, 0, 1)], color="#1F2937", width=1.3)
    top, left, right = at(1, 0, 0), at(0, 1, 0), at(0, 0, 1)
    c.text((top[0], top[1] + 0.35), STRUT + "calcium", color=CA)
    c.text((left[0] - 0.2, left[1] - 0.05), STRUT + "magnesium", pos="left", gap=0, color=MG)
    c.text((right[0] + 0.2, right[1] - 0.05), STRUT + "Na + K", pos="right", gap=0, color=SALT)
    for n, *s in SHARE:
        if n not in NAMED:
            dot(c, at(*s), ANALYTE, 0.085, hollow=True)
    for n, *s in SHARE:
        if n in NAMED:
            q, to = at(*s), NAMED[n]
            c.segment(q, to, color=TITRANT, width=0.7)
            dot(c, q, TITRANT, 0.11)
            right = to[0] > q[0]
            c.text((to[0] + (0.1 if right else -0.1), to[1]), STRUT + n, pos="right" if right else "left", gap=0, color=TITRANT)
    c.text((0.2, 8.4), STRUT + "percent of the plus charges", pos="right", gap=0, color=GREY)

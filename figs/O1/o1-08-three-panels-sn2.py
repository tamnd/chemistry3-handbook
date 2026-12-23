"""O1, Chapter 8, fig:sub-three-panels. One SN2 act in arrows, energy and space, with the same three moments in each row."""

import numpy as np
from _o1_08 import CENTRE, IN, OUT, ball, dash, mark, page, state, step, table, umbrella, words

from chb.figlib import FULL, figure

M = step("hydroxide-and-bromomethane")
HILL = 4.184 * float(next(r["e_kcal_per_mol"] for r in table("rates-1946", "arrhenius") if r["bromide"] == "bromomethane"))
assert round(HILL) == 84
XS = (2.6, 6.8, 11.0)


def number(c, x, y, k):
    c.circle((x, y), 0.24, fill="white", color="ink", width=0.8)
    c.text((x, y), str(k))


def model(c, x, y, n, scale=0.52):
    """The moment with the part n of the new bond, a little turned, so that the three hydrogen atoms stand apart."""
    o, k, b, *hs = [np.array(p) for p in umbrella(n)]
    see = lambda p: np.array([x + scale * (p[0] + 0.3 * p[2]), y + scale * (p[1] - 0.16 * p[2])])
    for p, part in ((o, n), (b, 1 - n)):
        u, v = see(p), see(k)
        if part > 0.95:
            c.segment(u, v, color="ink", width=1.4)
        elif part > 0.05:
            dash(c, u, v, "ink", 1.2)
    for h in sorted(hs, key=lambda p: p[2]):
        if h[2] <= 0:
            c.segment(see(k), see(h), color="ink", width=1.4)
            ball(c, see(h), 0.17, "white")
    ball(c, see(k), 0.25, CENTRE)
    for h in hs:
        if h[2] > 0:
            c.segment(see(k), see(h), color="ink", width=1.4)
            ball(c, see(h), 0.17, "white")
    ball(c, see(o), 0.27, IN, "$\\mathrm{O}$")
    ball(c, see(b), 0.33, OUT, "$\\mathrm{Br}$")
    return see


@figure("o1-08-three-panels-sn2", size=(FULL, 3.5), kind="drawing",
        alt="Three rows with the moments 1, 2 and 3 side by side. Arrows: hydroxide and bromomethane with two curved arrows, then the state on "
            "top with two dashed bonds and one minus charge, then methanol and bromide. Energy: a curve that starts at 1, goes over one hill of 84 kJ/mol "
            "at 2, and ends lower at 3. Space: in 1 the three hydrogen atoms lean to the left, toward the oxygen atom that comes; in 2 "
            "they stand upright; in 3 they lean to the right.")
def three_panels(c):
    page(c, FULL, 3.5)
    y1, y3 = 7.75, 1.35
    for k, x in enumerate(XS):
        number(c, x, 8.6, k + 1)
        if k:
            c.segment((x - 2.08, 0.3), (x - 2.08, 8.7), color="light", width=0.7)
    # row 1
    d, at = state(c, M, 1, XS[0] - 2.35, y1 - 0.2, letters=(3,))
    for n, colour in ((2, IN), (3, CENTRE), (4, OUT)):
        mark(c, at(n), colour, 0.32)
    x, y = XS[1], y1 - 0.2
    for q, t, colour in ((-1.3, r"\mathrm{HO}", IN), (0.0, r"\mathrm{CH_3}", CENTRE), (1.35, r"\mathrm{Br}", OUT)):
        mark(c, (x + q, y), colour, 0.36)
        c.label((x + q, y), t, pos="center")
    dash(c, (x - 0.95, y), (x - 0.36, y), "ink", 1.1)
    dash(c, (x + 0.38, y), (x + 0.98, y), "ink", 1.1)
    for s in (1, -1):
        c.path([(x + s * 1.75, y + 0.42), (x + s * 1.88, y + 0.42), (x + s * 1.88, y - 0.42), (x + s * 1.75, y - 0.42)], color="ink", width=0.8)
    c.label((x + 2.02, y + 0.42), "\\ddagger", pos="center")
    c.label((x + 2.02, y + 0.02), "-", pos="center")
    d, at = state(c, M, 2, XS[2] - 1.55, y, letters=(3,))
    for n, colour in ((2, IN), (3, CENTRE), (4, OUT)):
        mark(c, at(n), colour, 0.32)
    # row 2
    low, top, end = 3.35, 5.95, 2.85
    c.path([(0.75, 2.55), (0.75, 6.75)], color="ink", width=0.8, arrow="->")
    c.label((0.45, 6.6), "E", pos="center")
    pts = []
    for t in np.linspace(0, 1, 121):
        a, b = (low, top) if t < 0.5 else (end, top)
        q = np.clip((t if t < 0.5 else 1 - t) / 0.5 * 1.25 - 0.25, 0, 1)
        pts.append((XS[0] - 1.4 + t * (XS[2] - XS[0] + 2.8), a + (b - a) * (1 - np.cos(np.pi * q)) / 2))
    c.curve(pts, color="ink")
    c.path([(XS[0], low), (XS[0] + 1.5, low)], color="muted", width=0.7, dash="dashed")
    c.path([(3.9, low), (3.9, top)], color="muted", width=0.9, arrow="<->")
    c.segment((3.7, top), (XS[1] - 0.2, top), color="muted", width=0.6, dash="dashed")
    words(c, 3.75, 4.9, "84 kJ/mol", "ink", "left")
    for k, (x, y) in enumerate(((XS[0], low), (XS[1], top), (XS[2], end))):
        number(c, x, y + 0.42, k + 1)
        c.circle((x, y), 0.07, fill="ink", color=None)
    # row 3
    for x, n, off in zip(XS, (0.02, 0.5, 0.98), (0.25, 0.0, -0.25), strict=True):
        model(c, x + off, y3, n)

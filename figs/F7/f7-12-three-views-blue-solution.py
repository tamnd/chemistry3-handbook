"""F7, Chapter 12, fig:brk-three-views. A blue solution, a copper ion with two far neighbours and four near ones, and the pair that fell into two."""


import numpy as np
from _f7_12 import BLUE, DARK, MIRROR, SIX, TURN, act, d_cloud, page, paint, shelf, small_row, spot3, sticks, tie

from chb.figlib import FULL, figure

FAR = tuple(tuple((1.32 if p[2] else 0.98) * x for x in p) for p in SIX)


def water(c, v, p):
    """A water molecule with its oxygen atom at p, and its two hydrogen atoms outside."""
    n = np.asarray(p, float)
    n0 = n / np.linalg.norm(n)
    t = np.array(act(((0, 0, 1), (1, 0, 0), (0, 1, 0)), tuple(n0)), float)
    out = []
    for place, r, fill in ((n, 0.2, "#DC2626"), (n + 0.24 * n0 + 0.2 * t, 0.12, "white"), (n + 0.24 * n0 - 0.2 * t, 0.12, "white")):
        q, z = spot3(place, v)
        out.append((z, lambda q=q, r=r, fill=fill: c.circle(q, r * v[2], fill=fill, color=DARK, width=0.8)))
    return out


@figure("f7-12-three-views-blue-solution", size=(FULL, 2.7), kind="three-views",
        alt="Three views of one ion. What you see: a closed flask with a blue solution and a label. What the particles do: a copper ion in the middle with six water molecules, four of them near and two of them farther away, above and below. What the symbols say: the pair eg has fallen into two levels, with x squared minus y squared above and one electron in it, and z squared below with two electrons.")
def views(c):
    page(c, FULL, 2.7)
    for x, words in ((1.85, "what you see"), (6.0, "what the particles do"), (10.9, "what the symbols say")):
        c.text((x, 6.5), words)
    a = [(0.62, 0.85), (3.12, 0.85), (2.49, 2.75), (1.25, 2.75)]
    c.path(a, closed=True, color=None, fill=BLUE)
    c.path([(1.62, 5.05), (1.62, 3.9), (0.59, 0.85), (3.15, 0.85), (2.12, 3.9), (2.12, 5.05)], color=DARK, width=1.4)
    c.path([(1.66, 4.75), (2.08, 4.75), (2.16, 5.4), (1.58, 5.4)], closed=True, color=DARK, fill="#D6B98C", width=1.0)
    c.segment((1.25, 2.75), (2.49, 2.75), color="#0369A1", width=1.0)
    c.path([(1.17, 1.15), (2.57, 1.15), (2.57, 1.95), (1.17, 1.95)], closed=True, color=DARK, fill="white", width=0.9)
    c.label((1.87, 1.55), r"\mathrm{Cu^{2+}}", pos="center", size="small")
    v = (24, 14, 1.38, (6.0, 3.2))
    paint(sticks(c, v, FAR, metal=False) + [q for p in FAR for q in water(c, v, p)] + [(0, lambda: c.circle(v[3], 0.36, fill="#C2773B", color=DARK, width=1.0))])
    c.label(v[3], r"\mathrm{Cu}", pos="center", size="small", color="white")
    shelf(c, 8.75, 3.3, 1.1, small_row("Eg"), many=2, side="left", color=DARK)
    for name, y, n, r, color in (("x2", 4.7, 1, "B1g", MIRROR), ("z2", 1.9, 2, "A1g", TURN)):
        shelf(c, 10.55, y, 0.75, small_row(r), electrons=n, color=color)
        tie(c, (9.88, 3.3), (10.52, y))
        paint(d_cloud(c, (24, 20, 1.0, (12.75, y)), name, 0.58, size=None))

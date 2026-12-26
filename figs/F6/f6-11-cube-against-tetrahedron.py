"""F6, Chapter 11, fig:irb-cube-tetrahedron. What two cubes can share, and what two tetrahedra of pairs can share."""

import numpy as np
from _f6_11 import FULL, GREEN, GREY, RED, SOURCE, bold, cube, figure, page, say

ALL = {a + b + d for a in "lr" for b in "du" for d in "fb"}
TETRA = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)], float)


def turned(up):
    """The tetrahedron turned so that the direction up points to the right."""
    a = np.array(up, float) / np.linalg.norm(up)
    h = np.array((0.2, 1.0, 0.1))
    b = h - a * (h @ a)
    b /= np.linalg.norm(b)
    return TETRA @ np.array([a, b, np.cross(a, b)]).T


def flat(p, x, y, s):
    return x + s * (p[0] + 0.32 * p[2]), y + s * (p[1] + 0.22 * p[2])


def body(c, pts, x, y, s, col, shared):
    for i in range(4):
        for j in range(i):
            c.segment(flat(pts[i], x, y, s), flat(pts[j], x, y, s), color=GREY, width=1.1)
    for i in range(4):
        a, b = flat(pts[i], x, y, s)
        for e in (-0.09, 0.09):
            c.circle((a + e, b), 0.075, n=24, color=RED if i in shared else col, fill=RED if i in shared else col)


@figure("f6-11-cube-against-tetrahedron", size=(FULL, 3.2), aspect="auto", kind="structure",
        alt="Upper row: two cubes that share one corner, an edge and a face, with one, two and four red electrons. Lower row: two tetrahedra with a pair of electrons at each corner that share one corner, an edge and a face, with one, two and three red pairs, which are two, four and six electrons.")
def both(c):
    page(c, FULL, 3.2)
    s = 0.82
    for x, (dx, dy), names, words in ((2.2, (s * 1.42, s * 1.34), ("rub",), "1 electron"), (6.0, (s * 1.42, s * 0.34), ("rdb", "rub"), "2 electrons"), (10.3, (s, 0), ("rdf", "ruf", "rdb", "rub"), "4 electrons")):
        y = 5.0 if len(names) == 1 else 5.4
        cube(c, x + dx, y + dy, s, ALL, GREEN)
        at = cube(c, x, y, s, ALL, SOURCE)
        for n in names:
            c.circle(at[n], 0.125, n=30, color=RED, fill=RED)
        say(c, x + 1.15, 4.45, words, color=RED)
    say(c, 0.1, 6.4, [bold("cubes"), "share"], pos="right")
    say(c, 0.1, 2.4, [bold("pairs"), "share"], pos="right")
    c.segment((0.1, 4.0), (13.36, 4.0), color="#D1D5DB", width=0.7)
    for x, up, idx, words in ((3.3, (1, 1, 1), (0,), "2 electrons"), (7.1, (1, 0, 0), (0, 1), "4 electrons"), (11.3, (-1, -1, -1), (1, 2, 3), "6 electrons")):
        a = turned(up)
        mid = a[list(idx)].mean(axis=0)
        if len(idx) == 3:
            b = a.copy()
            b[:, 0] = 2 * mid[0] - a[:, 0]
        else:
            b = 2 * mid - a
        k = 0.62
        body(c, b - mid, x, 2.3, k, GREEN, idx)
        body(c, a - mid, x, 2.3, k, SOURCE, idx)
        say(c, x, 0.65, words, color=RED)
        say(c, x, 0.2, {1: "a single bond", 2: "a double bond", 3: "a triple bond"}[len(idx)])

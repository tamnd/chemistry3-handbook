"""B3, Chapter 1, fig:tfp-which-bond. The bond that each enzyme opens. The enzyme of the pancreas that cuts RNA opens the bond from P to the O of carbon 5'; the one that cuts DNA leaves the phosphate at carbon 5', so it opens the bond from P to the O of carbon 3'."""

import itertools
import math

from _b3 import DNA, EDGE, PROTEIN, RNA, WRONG, page, tint
from _b3_01 import panel, scissors, words
from chb.figlib import FULL, figure


def atom(c, x, y, name, r=0.2):
    c.circle((x, y), r, fill="white", color=None)
    words(c, x, y, name)


def five(c, x, y, r=0.45, ink=EDGE):
    """The sugar as a pentagon: the corner with O is up, carbon 1' right, 2' right below, 3' left below, 4' left."""
    pts = [(x + r * math.cos(math.radians(90 - 72 * k)), y + r * math.sin(math.radians(90 - 72 * k))) for k in range(5)]
    c.polygon(pts, fill=tint(ink, 0.9), color=ink, width=1.2)
    atom(c, *pts[0], "O", 0.15)
    return pts


def link(c, x, ink, oh):
    """Two sugars with the phosphate between them: O3' above, O5' below."""
    top, low = five(c, x, 5.6, ink=ink), five(c, x, 1.75, ink=ink)
    for p in (top, low):
        c.segment(p[1], (p[1][0] + 0.4, p[1][1] + 0.2), color=EDGE, width=1.2)
        words(c, p[1][0] + 0.88, p[1][1] + 0.28, "base", colour="mutedtext")
    o3, ph, o5 = (top[3][0] - 0.15, 4.45), (x - 0.42, 3.7), (x - 1.1, 3.05)
    c5 = (x - 1.0, 2.3)
    for p, q in ((top[3], o3), (o3, ph), (ph, o5), (o5, c5), (c5, low[4])):
        c.segment(p, q, color=EDGE, width=1.3)
    c.segment((ph[0], ph[1]), (ph[0] + 0.6, ph[1] - 0.45), color=EDGE, width=1.3)
    for d in (-0.05, 0.05):
        c.segment((ph[0], ph[1] + d), (ph[0] + 0.68, ph[1] + 0.12 + d), color=EDGE, width=1.0)
    atom(c, *o3, "O")
    atom(c, *ph, "P")
    atom(c, *o5, "O")
    words(c, ph[0] + 0.85, ph[1] + 0.13, "O")
    words(c, ph[0] + 0.85, ph[1] - 0.55, "$O^-$")
    if oh:
        c.segment(top[2], (top[2][0] + 0.12, top[2][1] - 0.45), color=EDGE, width=1.3)
        c.circle((top[2][0] + 0.2, top[2][1] - 0.66), 0.3, fill=tint(WRONG, 0.75), color=WRONG, width=0.9)
        words(c, top[2][0] + 0.2, top[2][1] - 0.66, "OH")
    return o3, ph, o5


@figure("b3-01-which-bond-is-cut", size=(FULL, 3.15), aspect="auto", kind="structure",
        alt="Three plans with scissors. In a protein they open the bond between carbon and nitrogen. In RNA they open the bond from phosphorus to the oxygen of the next sugar, and an OH group stands beside the link. In DNA they open the bond from phosphorus to the oxygen of the sugar above, and there is no OH group.")
def which_bond_is_cut(c):
    page(c, FULL, 3.15)
    for k, (title, ink) in enumerate((("protein", PROTEIN), ("RNA", RNA), ("DNA", DNA))):
        x = 0.1 + 4.5 * k
        panel(c, x, 0.95, x + 4.35, 7.85, ink, 0.96)
        words(c, x + 2.18, 7.45, title, colour=ink)
    way = [(1.35, 6.75), (1.85, 6.0), (1.45, 5.2), (1.95, 4.45), (1.55, 3.65), (2.05, 2.9), (1.65, 2.1), (2.1, 1.4)]
    for p, q in itertools.pairwise(way):
        c.segment(p, q, color=EDGE, width=1.3)
    names = ["", "C", "C", "N", "C", "C", "N", ""]
    for j, s in ((1, 1), (4, -1)):
        c.segment(way[j], (way[j][0] + 0.55 * s, way[j][1]), color=EDGE, width=1.3)
        words(c, way[j][0] + 0.8 * s, way[j][1], f"$R_{1 if j == 1 else 2}$", colour="mutedtext")
    for j, s in ((2, -1), (5, 1)):
        for d in (-0.05, 0.05):
            c.segment((way[j][0], way[j][1] + d), (way[j][0] + 0.5 * s, way[j][1] + d), color=EDGE, width=1.0)
        words(c, way[j][0] + 0.7 * s, way[j][1], "O")
    for j, s in ((3, 1), (6, -1)):
        c.segment(way[j], (way[j][0] + 0.42 * s, way[j][1]), color=EDGE, width=1.3)
        words(c, way[j][0] + 0.6 * s, way[j][1], "H")
    for p, name in zip(way, names, strict=True):
        if name:
            atom(c, *p, name)
    m = ((way[2][0] + way[3][0]) / 2, (way[2][1] + way[3][1]) / 2)
    scissors(c, m[0] + 0.1, m[1] + 0.05, 0.75, 210, WRONG)
    o3, ph, o5 = link(c, 6.75, RNA, True)
    scissors(c, (ph[0] + o5[0]) / 2 - 0.1, (ph[1] + o5[1]) / 2 + 0.08, 0.75, -50, WRONG)
    o3, ph, o5 = link(c, 11.25, DNA, False)
    scissors(c, (ph[0] + o3[0]) / 2 - 0.12, (ph[1] + o3[1]) / 2 - 0.02, 0.75, 10, WRONG)
    for k, t in enumerate(("between C and N", "between P and O", "between P and O")):
        words(c, 2.28 + 4.5 * k, 0.45, t)

"""T3, Chapter 8, fig:dgr-weak-link-by-design. A chain without and with an ester; water and an enzyme open the second one."""

from _t3 import RIGHT, STRUT, arrow, page, words
from _t3_08 import spot, tail, water

from chb.figlib import FULL, figure


@figure("t3-08-weak-link-by-design", size=(FULL, 3.3), kind="molecule-3d",
        alt="Three rows. A plain zigzag chain of sixteen atoms. The same chain with one ester group in the middle. Below, two "
            "shorter pieces: one ends in an acid group, the other in an OH group.")
def views(c):
    page(c, FULL, 3.3)
    tail(c, 1.2, 7.1, 18, step=0.6, rise=0.16, width=1.7)
    words(c, 6.7, 6.4, "only carbon atoms in the row: no place to begin but the two ends", colour="mutedtext")
    S = 0.6
    def ester(x, y):
        a = tail(c, x, y, 9, step=S, rise=0.16, width=1.7)
        e = a[-1]
        co = (e[0] + S, y + 0.16)
        spot(c, co[0] + 0.25, co[1] + 0.1, RIGHT, 0.72)
        c.segment(e, co, width=1.7)
        for d in (-0.05, 0.05):
            c.segment((co[0] + d, co[1]), (co[0] + d, co[1] + 0.42), width=1.3)
        c.text((co[0], co[1] + 0.62), STRUT + "O", pos="center", gap=0)
        o = (co[0] + S, y - 0.16)
        c.segment(co, (o[0] - 0.17, o[1] + 0.09), width=1.7)
        c.text(o, STRUT + "O", pos="center", gap=0)
        b = [(o[0] + S * (i + 1), y + (0.16 if i % 2 == 0 else -0.16)) for i in range(7)]
        c.segment((o[0] + 0.17, o[1] + 0.09), b[0], width=1.7)
        c.path(b, width=1.7)
    ester(1.2, 4.7)
    words(c, 6.7, 3.65, "water and an enzyme", colour=RIGHT)
    arrow(c, [(4.4, 3.9), (4.4, 2.6)], colour=RIGHT, width=2)
    arrow(c, [(9.0, 3.9), (9.0, 2.6)], colour=RIGHT, width=2)
    a = tail(c, 0.6, 1.8, 9, step=S, rise=0.16, width=1.7)
    co = (a[-1][0] + S, 1.96)
    c.segment(a[-1], co, width=1.7, color=RIGHT)
    for d in (-0.05, 0.05):
        c.segment((co[0] + d, co[1]), (co[0] + d, co[1] + 0.4), width=1.3, color=RIGHT)
    c.text((co[0], co[1] + 0.6), STRUT + "O", pos="center", gap=0, color=RIGHT)
    c.segment(co, (co[0] + 0.42, 1.73), width=1.7, color=RIGHT)
    c.text((co[0] + 0.72, 1.64), STRUT + "OH", pos="center", gap=0, color=RIGHT)
    c.text((8.15, 1.64), STRUT + "HO", pos="center", gap=0, color=RIGHT)
    b = [(8.9 + S * i, 1.96 if i % 2 == 0 else 1.64) for i in range(7)]
    c.segment((8.45, 1.73), b[0], width=1.7, color=RIGHT)
    c.path(b, width=1.7)
    words(c, 3.8, 0.8, "an acid, as in soap")
    words(c, 10.6, 0.8, "an alcohol")

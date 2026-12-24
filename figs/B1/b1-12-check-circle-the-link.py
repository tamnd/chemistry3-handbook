"""B1, Chapter 12, fig:dna-link. A piece of a chain with the bases G, U and C, and the letters X, Y and Z at three bonds."""

from _b1 import RNA, page, tint
from _b1_12 import HOT, group, heading, line, pentagon, tile
from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H, STEP, R, X = 3.55, 2.95, 0.62, 5.9


@figure("b1-12-check-circle-the-link", size=(FULL, H), kind="structure",
        alt="A piece of a chain that runs down the page, with three rings of five atoms. The strips at the right have the letters G, U and C from the top down. Each ring has an OH group at its lower right corner. The letter X points at the bond from a phosphorus atom to the oxygen atom that leads to carbon 5 of the second ring. The letter Y points at the bond from the second ring to its strip. The letter Z points at the bond from the second ring to the oxygen atom at its carbon 3.")
def f(c):
    page(c, FULL, H)
    last = None
    for k, letter in enumerate("GUC"):
        y = 7.55 - STEP * k
        s = pentagon((X, y), R)
        c.polygon([s[n] for n in ("C1", "O4", "C4", "C3", "C2")], color=None, fill=tint(RNA, 0.86), layer=FILL)
        line(c, s["C1"], s["O4"], 0, 0.17)
        line(c, s["C4"], s["O4"], 0, 0.17)
        c.path([s["C4"], s["C3"], s["C2"], s["C1"]], color="ink", width=1.0)
        group(c, s["O4"], "O")
        c.segment(s["C1"], s["C1"] + (0.9, 0), color="ink", width=1.0)
        tile(c, s["C1"] + (0.9, 0), letter, RNA, 0.8)
        oh = s["C2"] + (0.3, -0.5)
        line(c, s["C2"], oh, 0, 0.17)
        group(c, oh, "OH")
        five = s["C4"] + (-0.2, 0.5)
        c.segment(s["C4"], five, color="ink", width=1.0)
        top = five + (-0.5, 0.28)
        line(c, five, top, 0, 0.17)
        group(c, top, "O")
        if last is None:
            c.segment(top + (-0.17, 0.05), top + (-0.75, 0.2), color="mutedtext", width=0.9, dash="dashed")
        else:
            p = ((last + top) / 2)
            p = (min(last[0], top[0]) - 0.55, p[1])
            line(c, last, p, 0.17, 0.17)
            line(c, p, top, 0.17, 0.17)
            for d in ((-0.62, 0.42), (-0.62, -0.42)):
                q = (p[0] + d[0], p[1] + d[1])
                if d[1] > 0:
                    for e in (-0.045, 0.045):
                        line(c, (p[0] + 0.7 * e, p[1] + e), (q[0] + 0.7 * e, q[1] + e), 0.18, 0.18)
                else:
                    line(c, p, q, 0.18, 0.18)
                group(c, q, "O")
                if d[1] < 0:
                    c.label((q[0] - 0.24, q[1] + 0.12), "-", pos="center", box=(0.18, 0.18), color="ink")
            group(c, p, "P")
            if k == 1:
                m = ((p[0] + top[0]) / 2, (p[1] + top[1]) / 2)
                heading(c, m[0] - 0.2, m[1] - 0.3, "X", HOT)
        last = s["C3"] + (-0.35, -0.5)
        line(c, s["C3"], last, 0, 0.17)
        group(c, last, "O")
        if k == 1:
            m = s["C1"] + (0.45, 0)
            heading(c, m[0], m[1] + 0.32, "Y", HOT)
            m = (s["C3"] + last) / 2
            heading(c, m[0] - 0.36, m[1] + 0.12, "Z", HOT)
        if k == 2:
            c.segment(last + (-0.06, -0.17), last + (-0.2, -0.6), color="mutedtext", width=0.9, dash="dashed")

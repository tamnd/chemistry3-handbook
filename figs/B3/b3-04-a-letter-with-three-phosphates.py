"""B3, Chapter 4, fig:rpl-letters. The four letters dATP, dCTP, dGTP and dTTP as signs: three phosphates in a row, the sugar and the base."""

from _b3 import DNA, GREY, page, tint
from _b3_01 import words
from _b3_04 import bond, ring5
from _b3_strand import base, end
from chb.figlib import FULL, figure

STAYS, LEAVES = "#0F6868", "#BE123C"


@figure("b3-04-a-letter-with-three-phosphates", size=(FULL, 2.5), aspect="auto", kind="structure",
        alt="Four signs. Each has three circles with P in a row, a pentagon for the sugar and a block for the base: A, C, G and T. The circle next to the sugar has a teal colour and stays. The two others have a red edge and leave.")
def letters(c):
    page(c, FULL, 2.5)
    for k, a in enumerate("ACGT"):
        x, y = 0.75 + 6.8 * (k % 2), 4.35 - 2.55 * (k // 2)
        ps = [(x + 1.0 * j, y) for j in range(3)]
        s = (x + 3.55, y)
        for p, q in ((ps[0], ps[1]), (ps[1], ps[2]), (ps[2], (s[0] - 0.35, y + 0.15))):
            bond(c, p, q)
        for j, p in enumerate(ps):
            ink = STAYS if j == 2 else LEAVES
            c.circle(p, 0.33, fill=tint(ink, 0.8), color=ink, width=1.4)
            words(c, *p, "P")
        ring5(c, *s, 0.42)
        end(c, s[0] - 0.4, y - 0.42, "5", "left")
        c.segment((s[0] + 0.25, y - 0.33), (s[0] + 0.45, y - 0.7), color="#374151", width=1.2)
        words(c, s[0] + 0.55, y - 0.72, "OH", "right")
        base(c, s[0], y + 0.27, a, width=0.62)
        words(c, s[0] + 0.75, y + 0.35, f"d{a}TP", "right", DNA)
        if k < 2:
            words(c, x + 0.5, y + 0.7, "leave together", colour=LEAVES)
            words(c, x + 2.0, y + 0.7, "stays", colour=STAYS)
    words(c, 13.3, 0.25, "three phosphates, a sugar and a base", "left", GREY)

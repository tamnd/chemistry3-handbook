"""M1, Chapter 11, fig:tac-check-face. Check question: a metal with two walls below. Where does the methyl group point at the right place, and then at the left place?"""

from _m1_11 import CRYSTAL, GREY, ONE, page, tint, words
from chb.figlib import FULL, figure


@figure("m1-11-check-which-face", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A metal in the middle, a wall below the right place and a wall below the left place. At each place two dashed positions for the methyl group are marked, A above and B below.")
def check_which_face(c):
    page(c, FULL, 1.95)
    m = (6.7, 3.1)
    for s, name in ((-1, "left place"), (1, "right place")):
        x = m[0] + 2.4 * s
        c.polygon([(x - 0.95, 0.45), (x + 0.95, 0.45), (x + 0.95, 1.55), (x - 0.95, 1.55)], fill=tint(GREY, 0.7), color=GREY, width=1.1)
        words(c, x, 1.0, "wall")
        a, b = (x - 0.4 * s, m[1]), (x + 0.45 * s, m[1])
        c.segment(m, a, color=ONE, width=1.2, dash="dashed")
        for t in (-0.06, 0.06):
            c.segment((a[0], a[1] + t), (b[0], b[1] + t), color=ONE, width=1.4)
        for up, letter in ((1, "A"), (-1, "B")):
            q = (b[0] + 0.6 * s, m[1] + 0.95 * up)
            c.segment(b, (b[0] + 0.42 * s, m[1] + 0.67 * up), color=ONE, width=1.0, dash="dotted")
            c.circle(q, 0.3, fill="white", color=ONE, width=1.2, dash="dashed")
            words(c, *q, letter, colour=ONE)
        for p in (a, b):
            c.circle(p, 0.12, fill=ONE, color="white", width=0.4)
        words(c, x + 2.0 * s, m[1], name, colour=GREY, pos="left" if s < 0 else "right")
    c.circle(m, 0.34, fill=CRYSTAL, color="white", width=0.6)
    words(c, m[0], 2.4, "metal", colour=CRYSTAL)

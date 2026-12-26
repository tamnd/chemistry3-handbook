"""M1, Chapter 14: long chains with knots and shorter chains beside a crystal."""

from _m1_14 import CRYSTAL, ONE, page, panel, tangle, tint, words

from chb.figlib import FULL, figure

H = 2.6


@figure("m1-14-why-shorter-crystallize", size=(FULL, H), aspect="auto", kind="particles",
        alt="Two panels, each with a crystal of straight parallel lines at the left and chains beside it. Left panel: two long tangled "
             "lines, one of which lies in the crystal with only a short piece. Right panel: the same mass in short pieces, many of them "
             "straight and in the crystal, which is wider.")
def shorter(c):
    page(c, FULL, H)
    for k, (t, n) in enumerate((("long chains: held by their knots", 5), ("shorter chains: they find a place", 9))):
        x = 0.2 + 6.7 * k
        panel(c, x, 0.3, x + 6.35, 5.4, k=0.97)
        words(c, x + 3.17, 5.85, t)
        wide = 0.26 * n
        c.polygon([(x + 0.3, 0.6), (x + 0.4 + wide, 0.6), (x + 0.4 + wide, 5.1), (x + 0.3, 5.1)], fill=tint(CRYSTAL, 0.88), color=None)
        for j in range(n):
            c.segment((x + 0.46 + 0.26 * j, 0.7), (x + 0.46 + 0.26 * j, 5.0), color=CRYSTAL, width=1.6)
        if k == 0:
            tangle(c, (x + 2.0, 0.7, x + 6.1, 5.0), 3, 230, 12, ONE, 1.2)
            c.path([(x + 1.76, 1.5), (x + 1.76, 3.3), (x + 1.95, 3.8), (x + 2.5, 3.9), (x + 3.0, 3.4)], color=ONE, width=1.8)
        else:
            tangle(c, (x + 3.2, 0.7, x + 6.1, 5.0), 12, 26, 5, ONE, 1.2)
            for j, (a, b) in enumerate(((0.9, 2.3), (2.8, 4.3))):
                c.segment((x + 2.82, a), (x + 2.82, b), color=ONE, width=1.8)

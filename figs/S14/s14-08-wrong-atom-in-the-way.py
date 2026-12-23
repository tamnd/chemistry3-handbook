"""S14, Chapter 8, fig:met-wrong-atom-in-the-way. A hundred places of aluminium, without and with one atom of magnesium."""

import math

from _s14_08 import FILL, METALLIC, MINUS, NOTE, POOL, STRUT, core, electron, page, ring, tint

from chb.figlib import FULL, figure

D, N = 0.5, 10
BIG = 160 / 143                                                    # magnesium against aluminium: the radii of the atoms in their metals


@figure("s14-08-wrong-atom-in-the-way", size=(FULL, 2.75), kind="particles",
        alt="Two square layers of a hundred cores each. Left, all cores are alike, and four electrons run straight between the rows from one side to the other. Right, one core in the "
            "middle is larger and has a ring round it. The rows near it are pushed aside, and the two electrons that pass it are thrown off to other directions. Numbers under the layers: 65 and 53.")
def wrong_atom(c):
    page(c, FULL, 2.75)
    wrong = (4, 5)                                                 # column and row
    for k, x0 in enumerate((0.75, 7.75)):
        y0 = 1.65
        c.rounded_rect(x0 - 0.35, y0 - 0.35, x0 + 9 * D + 0.35, y0 + 9 * D + 0.35, 0.15, fill=POOL, color=None, layer=FILL)
        w = (x0 + D * wrong[0], y0 + D * wrong[1])
        for i in range(N):
            for j in range(N):
                p = (x0 + D * i, y0 + D * j)
                if k and (i, j) == wrong:
                    continue
                if k:                                              # the neighbours give way, less with each step
                    r = math.dist(p, w)
                    push = 0.085 * (D / r) ** 1.5
                    p = (p[0] + push * (p[0] - w[0]) / r, p[1] + push * (p[1] - w[1]) / r)
                c.circle(p, 0.115, fill=tint("#BE123C", 0.45), color="white", width=0.4)
        if k:
            c.circle(w, 0.115 * BIG * 1.35, fill="#7C2D12", color="white", width=0.4)
            ring(c, w, 0.27)
        left, right = x0 - 0.3, x0 + 9 * D + 0.3
        for row in (1, 4, 5, 8):
            y = y0 + D * (row + 0.0) - D / 2
            if not k or row in (1, 8):
                c.arrow((left + 0.1, y), (right, y), color=MINUS, width=1.3)
            else:
                turn = (w[0] - 0.28, y)
                end = (w[0] - 1.2, y0 + 9 * D + 0.25) if row == 5 else (w[0] + 1.6, y0 - 0.25)
                c.segment((left + 0.1, y), turn, color=MINUS, width=1.3)
                c.arrow(turn, end, color=MINUS, width=1.3)
            electron(c, left + 0.1, y, 0.09)
        c.text((x0 + 4.5 * D, 0.95), STRUT + ("pure aluminium" if not k else "1 atom of 100 is magnesium"), pos="center")
        c.text((x0 + 4.5 * D, 0.42), STRUT + ("conducts 65" if not k else "conducts 53"), pos="center", color=METALLIC)

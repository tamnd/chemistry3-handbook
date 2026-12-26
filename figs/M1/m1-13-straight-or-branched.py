"""M1, Chapter 13, fig:hrd-straight-or-branched. Two sorts of polyethylene on the scale of the density, with the share of crystals."""

import math

from _m1_13 import CRYSTAL, ONE, TWO, Scale, dot, lines, page, share, words

from chb.figlib import FULL, figure


TICKS = (0.90, 0.92, 0.94, 0.96, 0.98)
assert [round(100 * share(r, 0.855, 1.0)) for r in (0.92, 0.96)] == [49, 75]


@figure("m1-13-straight-or-branched", size=(FULL, 2.7), kind="structure",
        alt="Left: a long line with many side arms, code 4, at 0.92 grams per cubic centimetre and 49 percent of crystal. Right: lines without arms side by side, code 2, from 0.93 to 0.97. Below, a "
            "scale of the density and beneath it the shares 34, 49, 62, 75 and 88 percent.")
def sorts(c):
    page(c, FULL, 2.7)
    s = Scale(2.6, 13.0, 0.89, 0.985)
    y = 1.75
    c.segment((s.x0, y), (s.x1, y), color="ink", width=0.9)
    words(c, 0.1, y - 0.42, "density, g/cm³", pos="right")
    words(c, 0.1, y - 1.1, "crystal, percent", CRYSTAL, "right")
    for r in TICKS:
        c.segment((s(r), y - 0.08), (s(r), y + 0.08), color="ink", width=0.9)
        words(c, s(r), y - 0.42, f"{r:.2f}")
        words(c, s(r), y - 1.1, str(round(100 * share(r, 0.855, 1.0))), CRYSTAL)
    dot(c, (s(0.92), y), "circle", TWO, r=0.14)
    c.segment((s(0.93), y), (s(0.97), y), color=ONE, width=5.0)
    x = s(0.92)
    pts = [(p, 4.35 + 0.18 * math.sin(1.7 * p)) for p in [x - 2.55 + 0.1 * k for k in range(40)]]
    c.path(pts, color=TWO, width=1.6)
    for k in range(3, 38, 5):
        a = 1 if k % 2 else -1
        c.path([pts[k], (pts[k][0] + 0.15, pts[k][1] + 0.4 * a), (pts[k][0] + 0.05, pts[k][1] + 0.8 * a)], color=TWO, width=1.3)
    words(c, x, 5.75, "code 4: many branches", TWO)
    c.arrow((x, 3.3), (x, y + 0.3), color=TWO)
    x = s(0.95)
    for k in range(5):
        c.path([(x - 1.5 + 0.12 * j, 3.65 + 0.33 * k + (0.1 if j % 2 else 0)) for j in range(30)], color=ONE, width=1.4)
    words(c, x + 0.3, 5.75, "code 2: few branches", ONE)
    c.arrow((x, 3.4), (x, y + 0.3), color=ONE)

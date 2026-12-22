"""S13, Chapter 1, fig:ray-paper-neutral. A neutral bit of paper far from a balloon and near it: the charges shift, and the near
pull is stronger than the far push."""

import math

from _s13_01 import ELECTRON, PROTON, RUBBER, WIDE, electron, figure, page, proton, tint


@figure("s13-01-paper-is-neutral-too", size=(WIDE, 2.2), kind="particles",
        alt="Two pictures. Left: a bit of paper with nothing near it, with four plus and four minus at the same height. Right: the lower edge of a "
            "balloon with minus charge over the paper. In the paper the plus have moved up and the minus have moved down. A long "
            "arrow up is named pull, and a shorter arrow down is named push.")
def paper(c):
    page(c, WIDE, 2.2)
    for x0, near in ((0.4, False), (4.9, True)):
        c.rounded_rect(x0, 1.0, x0 + 3.6, 2.5, 0.08, color="ink", width=0.9, fill="white")
        for i in range(4):
            x = x0 + 0.5 + 0.87 * i
            if near:
                proton(c, x, 2.15, 0.2)
                electron(c, x, 1.35, 0.2)
            else:
                proton(c, x - 0.21, 1.75, 0.2)
                electron(c, x + 0.21, 1.75, 0.2)
    c.text((2.2, 0.85), "no balloon near", pos="below", gap=2)
    c.text((6.7, 0.85), "paper under the balloon", pos="below", gap=2)
    c.path([(6.7 + 2.2 * math.cos(math.radians(a)), 5.9 + 2.0 * math.sin(math.radians(a))) for a in range(196, 345, 4)], color=RUBBER, width=1.1,
           fill=tint(RUBBER, 0.8), closed=False)
    for i in range(5):
        electron(c, 5.55 + 0.58 * i, 4.4 + 0.07 * (i - 2) ** 2, 0.2)
    c.arrow((9.0, 1.75), (9.0, 3.55), color=PROTON, width=1.8)
    c.text((9.15, 2.9), "pull", pos="right", gap=1, color=PROTON)
    c.arrow((9.75, 1.75), (9.75, 0.95), color=ELECTRON, width=1.8)
    c.text((9.9, 1.25), "push", pos="right", gap=1, color=ELECTRON)

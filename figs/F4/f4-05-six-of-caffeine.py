"""F4, Chapter 5, fig:ske-six. The six of caffeine: two rings and four double lines."""

import numpy as np
from _f4_skel import COUNT, MARK, page, skeleton, tint

from chb.figlib import WIDE, figure, molecules

COLOURS = "real"
MOL = molecules.structure("structures/caffeine.yaml")
DOUBLE = [b for b in MOL.bonds if b.order == 2]
RINGS = MOL.rings()
assert len(DOUBLE) == 4 and len(RINGS) == 2 and (2 * 8 + 2 + 4 - 10) / 2 == 6


@figure("f4-05-six-of-caffeine", size=(WIDE, 2.0), aspect="auto", kind="structure",
        alt="The skeleton of caffeine. Its two rings are filled with a light colour and numbered 1 and 2. Its four double lines have a mark "
            "each, numbered 3 to 6. Beside it: 2 rings plus 4 double lines is 6.")
def six_of_caffeine(c):
    page(c, WIDE, 2.0)
    ghost = skeleton(c, MOL, (3.0, 2.55), bond=1.15)
    for k, r in enumerate(sorted(RINGS, key=len, reverse=True)):
        p = [ghost.at[i] for i in r]
        m = sum(p) / len(p)
        c.polygon([tuple(m + 0.8 * (q - m)) for q in p], fill=tint(MARK, 0.85), color=None)
        c.circle(m, 0.2, n=40, fill=MARK, color="white", width=0.8)
        c.text(m, rf"\small {k + 1}", color="white")
    inside = [sum(ghost.at[i] for i in r) / len(r) for r in RINGS]
    for k, b in enumerate(DOUBLE):
        m = (ghost.at[b.a] + ghost.at[b.b]) / 2
        q = min(inside, key=lambda z, m=m: abs(z - m).sum())
        side = ghost.at[b.b] - ghost.at[b.a]
        n = np.array([-side[1], side[0]]) / np.hypot(*side)
        s = 1 if n @ (m - q) > 0 else -1
        p = m + 0.37 * s * n
        c.circle(p, 0.2, n=40, fill=COUNT, color="white", width=0.8)
        c.text(p, rf"\small {k + 3}", color="white")
    c.text((6.4, 3.6), r"\strut 2 rings", pos="right", gap=0, color=MARK)
    c.text((6.4, 2.95), r"\strut 4 double lines", pos="right", gap=0, color=COUNT)
    c.segment((6.3, 2.55), (9.6, 2.55), width=0.8)
    c.label((6.4, 2.1), r"\tfrac{1}{2}(2\cdot 8+2+4-10)=6", pos="right", gap=0)

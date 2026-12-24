"""F7, Chapter 8, fig:wig-stay-ammonia. Ammonia from above under a turn and under a mirror, with rings around the atoms that stay."""

import math

from _f7 import MIRROR, TURN, around, page
from _f7_08 import AMMONIA, CLASS, RIGHT, act, ammonia, polar

from chb.figlib import FULL, figure


@figure("f7-08-who-stays-in-ammonia", size=(FULL, 2.2), kind="drawing",
        alt="Ammonia from above, twice. Under the turn C3 a bent arrow leads from each hydrogen atom to the next, and only the nitrogen atom has a green ring: 1 atom stays. Under a mirror, drawn as a broken line through the nitrogen atom and H1, these two have rings, and H2 and H3 change places: 2 atoms stay.")
def stay(c):
    page(c, FULL, 2.2)
    for x, k, words in ((3.3, 1, "1 atom stays"), (10.0, 2, "2 atoms stay")):
        at, m = (x, 3.2), CLASS["C3v"][k][0]
        ring = [i for i, p in enumerate(AMMONIA) if k == 1 and math.dist(act(m, p), p) < 1e-6]
        if k == 1:
            for a in (0, 120, 240):
                around(c, at, 1.55, a + 16, 88, TURN)
        else:
            ring = [0, 1]
            c.segment(polar(1.75, 180, at), polar(1.15 + 0.25, 0, at), color=MIRROR, width=1.4, dash="dashed")
            c.path([polar(1.55, a, at) for a in range(138, 223, 4)], color=MIRROR, width=1.3, dash="dashed", arrow="<->")
            assert max(sum(math.dist(act(q, p), p) < 1e-6 for p in AMMONIA) for q in CLASS["C3v"][2]) == 2
        ammonia(c, at, 1.15, 0, 0.25, ring=ring, letters=True)
        c.label((x - 2.6, 3.2), "C_3" if k == 1 else r"\sigma_\mathrm{v}", pos="center", color=TURN if k == 1 else MIRROR)
        c.text((x, 0.45), words, color=RIGHT, tick=True)
        assert len(ring) == k

"""S14, Chapter 7, fig:rng-side-view. Both rings from the side."""

from _s14 import MARK, page
from _s14_06 import built
from _s14_07 import CHAIR, FLAT, UP6

from chb.figlib import FULL, figure

BONDS = [(k, (k + 1) % 6, 1) for k in range(6)]
S = 1.45


@figure("s14-07-side-view-is-a-line", size=(FULL, 1.4), kind="molecule-3d",
        alt="Two rings of six carbon atoms from the side. Left, the atoms of benzene lie on one straight line. Right, those of cyclohexane stand on two "
            "levels, and an arrow between two dashed lines says 46 pm.")
def side(c):
    page(c, FULL, 1.4)
    c.segment((0.6, 2.2), (6.0, 2.2), color="muted", width=0.8, dash="dashed")
    built(c, [("C", q) for q in FLAT], BONDS, turn=16, tilt=0, scale=S, at=(3.3, 2.2), k=0.6)
    up = S * UP6
    for s in (-1, 1):
        c.segment((7.1, 2.2 + s * up), (12.75, 2.2 + s * up), color="muted", width=0.8, dash="dashed")
    built(c, [("C", q) for q in CHAIR], BONDS, turn=16, tilt=0, scale=S, at=(9.7, 2.2), k=0.6)
    c.arrow((12.45, 2.2 + up + 0.55), (12.45, 2.2 + up), color=MARK, width=1.2)
    c.arrow((12.45, 2.2 - up - 0.55), (12.45, 2.2 - up), color=MARK, width=1.2)
    c.text((12.45, 2.2 + up + 0.8), "46 pm", size="small", color=MARK)
    c.text((3.3, 0.45), "benzene: one line")
    c.text((9.7, 0.45), "cyclohexane: two levels")

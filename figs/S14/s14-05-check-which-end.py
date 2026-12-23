"""S14, Chapter 5, fig:une-check-which-end. Four bonds without their signs."""

from _s14_05 import bond, lean, page
from chb.figlib import WIDE, figure

FOUR = [("N", "H"), ("C", "Cl"), ("O", "F"), ("S", "H")]
assert [lean(*b) > 0 for b in FOUR] == [False, True, True, False]


@figure("s14-05-check-which-end", size=(WIDE, 1.0), kind="drawing",
        alt="Four bonds as two balls each: N with H, C with Cl, O with F, S with H. Above each ball is an empty box for its sign.")
def ends(c):
    page(c, WIDE, 1.0)
    for k, (a, b) in enumerate(FOUR):
        p, q = bond(c, 1.4 + 2.66 * k, 0.75, a, b, far=1.35, r=0.38, signs=False)
        for x, y in (p, q):
            c.rounded_rect(x - 0.3, y + 0.65, x + 0.3, y + 1.15, 0.05, color="muted", width=0.8, dash="dashed")

"""F7, Chapter 4, fig:mtb-plus-cards. A square card with a plus sign: a quarter turn goes through all four positions."""

from _f7 import TURN, page
from _f7_01 import DARK, PAPER, WRONG, flat

from chb.figlib import FULL, figure


@figure("f7-04-plus-sign-cards", size=(FULL, 1.2), kind="drawing",
        alt="A square card with a plus sign in the middle and a red dot in one corner, five times in a row. Blue arrows with C 4 lead from one to the next. The dot is at the upper right, the upper left, the lower left, the lower right and at the upper right again.")
def cards(c):
    page(c, FULL, 1.2)
    for k in range(5):
        at = (1.2 + 2.76 * k, 1.5)
        for pts, kw in (([(-1, -1), (1, -1), (1, 1), (-1, 1)], {"closed": True, "color": DARK, "fill": PAPER, "width": 1.2}), ([(-0.45, 0), (0.45, 0)], {"color": DARK, "width": 3.0}), ([(0, -0.45), (0, 0.45)], {"color": DARK, "width": 3.0})):
            c.path(flat(pts, at, 0.75, 90 * k), **kw)
        c.circle(flat([(0.7, 0.7)], at, 0.75, 90 * k)[0], 0.09, fill=WRONG, color=None)
        if k < 4:
            c.arrow((at[0] + 0.95, 1.5), (at[0] + 1.8, 1.5), color=TURN, width=1.3)
            c.label((at[0] + 1.38, 1.85), "C_4", pos="center", color=TURN, size="small")

"""O1, Chapter 11, fig:cjg-problem-three. Three pages of three learners about one cation, for a problem."""

from _o1 import both
from _o1_11 import page, words

from chb.figlib import FULL, figure

H = 2.4
LEFT, RIGHT = r"$\mathrm{H_2C{=}CH{-}\overset{+}{C}H_2}$", r"$\mathrm{H_2\overset{+}{C}{-}CH{=}CH_2}$"


@figure("o1-11-problem-three-drawings", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three rows. A: two drawings of the allyl cation with two half arrows between them. B: the same two drawings with one double-headed arrow. C: one drawing "
            "with two double bonds at the middle carbon atom and a plus sign at the right end.")
def three(c):
    page(c, FULL, H)
    for y, letter in ((5.1, "A"), (3.1, "B"), (1.1, "C")):
        words(c, 1.0, y, letter, "accent")
    for y in (5.1, 3.1):
        words(c, 4.0, y, LEFT)
        words(c, 9.4, y, RIGHT)
    both(c, (6.1, 5.1), 1.1)
    c.arrow((6.1, 3.1), (7.2, 3.1), color="ink", width=0.8, both=True)
    words(c, 4.0, 1.1, r"$\mathrm{H_2C{=}CH{=}\overset{+}{C}H_2}$")

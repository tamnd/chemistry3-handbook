"""S1, Chapter 7, fig:stk-cans-near. The two cans from near, with their signs."""

from _s1 import Art, box, oval, page, shadow
from _s1_07 import SIGN, can

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-07-cans-near", size=(FULL, 3.0), kind="drawing",
        alt="Two large cans of shining metal. The left one has rings round it and a square blue sign with the word steel. The right one has a narrow neck and a round orange "
            "sign with the word aluminium.")
def cans_near(c):
    page(c, FULL, 3.0)
    Art(c).shape(box(0.05, 0.05, 13.41, 7.57, 0.3), "#FFF6E3", "#C9B99C", 1.0)
    for x, kind in ((3.55, "steel"), (9.9, "aluminium")):
        a = Art(c, (x, 0.7), 2.45)
        shadow(a, 1.0, 0.02)
        can(a, kind, sign=False)
        a = Art(c, (x, 3.85))
        if kind == "steel":
            a.shape(box(-1.5, -1.1, 1.5, 1.1, 0.1), "#FFFFFF", SIGN[kind], 5)
        else:
            a.shape(oval((0, 0), 1.7, 1.2, n=80), "#FFFFFF", SIGN[kind], 5)
        a.word((0, 0), kind)

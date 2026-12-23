"""S13, Chapter 6, fig:tea-problem-judge-shells. Three drawings of a sulfur atom by three students."""

from _s13 import page, shells
from _s13_06 import SHELLS, core

from chb.figlib import FULL, figure

DRAWN = ((2, 8, 6), (2, 6, 8), (2, 8, 8))
assert DRAWN[0] == SHELLS["S"] and DRAWN[2] == SHELLS["Ar"] and [sum(d) for d in DRAWN] == [16, 16, 18]


@figure("s13-06-problem-judge-shells", size=(FULL, 2.2), kind="particles",
        alt="Three drawings with dashed rings around a nucleus with 16 plus. Drawing A has 2, 8 and 6 electrons from the inside to the "
            "outside. Drawing B has 2, 6 and 8. Drawing C has 2, 8 and 8.")
def judge(c):
    page(c, FULL, 2.2)
    for x, name, n in zip((2.3, 6.73, 11.16), "ABC", DRAWN, strict=True):
        shells(c, x, 3.2, n, first=0.72, step=0.6, r=0.14)
        core(c, x, 3.2, 16, r=0.38)
        c.text((x, 0.5), name)

"""S15, Chapter 7, fig:run-answer-draw-the-rest. Four N2 and six H2 after the reaction: four NH3 and two N2."""

from _s15 import MARK, STRUT, page, runs_out
from _s15_06 import crowd, eq
from _s15_07 import run

from chb.figlib import FULL, figure

eq("4 N2 + 6 H2 -> 4 NH3 + 2 N2")
assert run({"N2": 1, "H2": 3}, {"NH3": 2}, {"N2": 4, "H2": 6})[:3] == ("H2", {"NH3": 4.0}, {"N2": 2.0, "H2": 0.0})


@figure("s15-07-answer-draw-the-rest", size=(FULL, 1.75), kind="drawing",
        alt="Left, before: a box with four N2 and six H2. Right, after: a box with four NH3 and two N2. Beside it an empty place for the H2 with a dashed border.")
def f(c):
    page(c, FULL, 1.75)
    crowd(c, 0.2, 0.25, 5.3, 3.75, {"N2": 4, "H2": 6}, r=0.25, seed=6)
    crowd(c, 6.6, 0.25, 11.5, 3.75, {"NH3": 4, "N2": 2}, r=0.25, seed=3)
    c.arrow((5.45, 2.0), (6.45, 2.0), color=MARK, width=1.5)
    c.text((2.75, 4.1), "before")
    c.text((9.05, 4.1), "after")
    runs_out(c, 11.8, 1.5, 13.2, 2.5)
    c.text((12.5, 2.0), STRUT + r"no H$_2$")

"""T3, Chapter 8, fig:dgr-daughter-that-stays. A parent with 5 days and a daughter with 200 days, for one mole at the start."""

from _t3 import RIGHT, WRONG, page, says, words
from _t3_03 import Paper
from _t3_08 import left, math

from chb.figlib import FULL, figure


@figure("t3-08-daughter-that-stays", size=(FULL, 3.3), kind="graph",
        alt="Two curves over 200 days. The parent falls from 1 to nearly 0 in 30 days. The daughter rises to 0.91 on day 27 and "
            "then falls slowly to one half on day 200.")
def views(c):
    page(c, FULL, 3.3)
    f = Paper(c, (1.5, 12.0), (1.65, 7.3), (0, 200), (0, 1))
    f.bottom([0, 25, 50, 75, 100, 125, 150, 175, 200], "days")
    f.left([0, 0.25, 0.5, 0.75, 1.0], "mole", grid=True)
    a, b = math.log(2) / 5, math.log(2) / 200
    def daughter(t):
        return a / (b - a) * (math.exp(-a * t) - math.exp(-b * t))
    top = math.log(a / b) / (a - b)
    assert round(top) == 27 and round(daughter(top), 2) == 0.91 and round(daughter(30), 2) == 0.91 and round(daughter(200), 2) == 0.51
    c.path([f.at(i, left(i, 5)) for i in range(0, 61)], color=RIGHT, width=2)
    c.path([f.at(0.5 * i, daughter(0.5 * i)) for i in range(80)] + [f.at(i, daughter(i)) for i in range(40, 201, 4)], color=WRONG, width=2, dash="dashed")
    words(c, f.at(24, 0)[0], f.at(0, 0.13)[1], "the parent: 5 days", pos="right", colour=RIGHT)
    words(c, f.at(90, 0)[0], f.at(0, 0.88)[1], "the daughter: 200 days", pos="right", colour=WRONG)
    says(c, 13.2, 0.35, "computed from two half-lives")

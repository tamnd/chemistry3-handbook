"""B1, Chapter 3, fig:ami-problem-hands. Two wedge drawings of L-valine that look like mirror images and are the same molecule."""

from _b1 import STRUT, page
from _b1_03 import hand, star

from chb.figlib import WIDE, figure

ONE = [(90, "COO-", 0), (0, "VAL", 0), (180, "NH3+", 0), (270, "H", 1)]
TWO = [(90, "COO-", 0), (180, "VAL", 0), (0, "NH3+", 0), (270, "H", -1)]


@figure("b1-03-problem-two-drawings", size=(WIDE, 1.55), kind="structure",
        alt="Two wedge drawings of valine. In drawing 1 COO- is up, the side chain CH(CH3)2 at the right, NH3+ at the left and H down on a "
            "wedge. In drawing 2 COO- is up, NH3+ at the right, the side chain at the left and H down on a dashed bond.")
def draw(c):
    page(c, WIDE, 1.55)
    assert hand(ONE) == hand(TWO) == "L"
    for x, groups, k in ((2.4, ONE, "1"), (8.3, TWO, "2")):
        star(c, x, 1.85, groups, arm=0.95)
        c.text((x - 1.8, 3.55), STRUT + k)

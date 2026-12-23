"""B1, Chapter 3, fig:ami-check-hands. Four wedge drawings of alanine: A and C are L, B and D are D."""

from _b1 import STRUT, page
from _b1_03 import hand, star

from chb.figlib import FULL, figure

SHOW = {
    "A": ([(150, "NH3+", 0), (30, "COO-", 0), (250, "H", 1), (300, "CH3", -1)], "L"),
    "B": ([(150, "NH3+", 0), (30, "COO-", 0), (250, "CH3", 1), (300, "H", -1)], "D"),
    "C": ([(90, "CH3", 0), (210, "COO-", 0), (-20, "NH3+", -1), (300, "H", 1)], "L"),
    "D": ([(90, "COO-", 0), (210, "NH3+", 0), (-20, "CH3", 1), (290, "H", -1)], "D"),
}


@figure("b1-03-check-two-hands-of-four", size=(FULL, 1.6), kind="structure",
        alt="Four wedge drawings of alanine, A to D. In A NH3+ is at the upper left, COO- at the upper right, H on a wedge and CH3 on a dashed "
            "bond. In B CH3 is on a wedge and H on a dashed bond. In C CH3 is at the top, COO- at the lower left, NH3+ on a dashed bond at the "
            "right and H on a wedge. In D COO- is at the top, NH3+ at the lower left, CH3 on a wedge at the right and H on a dashed bond.")
def draw(c):
    page(c, FULL, 1.6)
    for k, (name, (groups, wanted)) in enumerate(SHOW.items()):
        assert hand(groups) == wanted, name
        x = 1.75 + 3.3 * k
        star(c, x, 1.75, groups, arm=0.9)
        c.text((x - 1.35, 3.7), STRUT + name)

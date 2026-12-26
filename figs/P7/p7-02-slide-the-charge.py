"""P7, Chapter 2, fig:sit-slide-the-charge. The two sums of a zinc ion against the step of the potential."""

from _p7 import STRUT, page
from _p7_numbers import F

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import physics as ph

W, GAP = 0.9 * FULL, 40.0
MEET = 1000 * GAP / (2 * F)
assert round(MEET, 2) == 0.21


@figure("p7-02-slide-the-charge", size=(W, 2.5), kind="graph",
        alt="The electrochemical potential of zinc ions against the step from 0 to 0.4 volts. In the metal it is a level line at 40 "
            "kilojoules for one mole. In the water it is a line that rises from zero. They meet at 0.21 volts. To the left ions "
            "leave the metal, to the right they come back.")
def slide(c):
    page(c, W, 2.5)
    f = ph.Frame(c, (0, 0.4), (0, 80), box=(1.3, 1.15, 10.4, 5.3))
    c.path([f(0, 0), f(MEET, 0), f(MEET, 80), f(0, 80)], closed=True, color=None, fill=tint("accent", 0.9), layer=BACK)
    f.axes("", "", "", "", xticks=(0, 0.1, 0.2, 0.3, 0.4), yticks=(0, 20, 40, 60, 80), over=0.2)
    f.curve(lambda v: GAP, 0, 0.4, color="ink", dash="dashed")
    f.curve(lambda v: 2 * F * v / 1000, 0, 0.4)
    c.helper(f(MEET, 0), f(MEET, GAP))
    c.circle(f(MEET, GAP), 0.1, width=1.1, fill="white")
    c.text(f(MEET, 0) + (0.08, 0.32), "0.21 V", pos="right", gap=1)
    c.text(f(0.4, GAP) + (0.1, 0), STRUT + "in the", pos="above right", gap=0)
    c.text(f(0.4, GAP) + (0.1, 0), STRUT + "metal", pos="below right", gap=0)
    c.text(f(0.33, 66) + (-0.15, 0.05), STRUT + "in the water", pos="left", color="accent", gap=1)
    c.text(f(0.1, 70), STRUT + "ions leave")
    c.text(f(0.31, 12), STRUT + "ions come back")
    c.text((5.85, 0.45), STRUT + "water above metal, V")
    c.label((1.2, 5.65), r"\tilde\mu\ \text{in kJ/mol}", pos="above right", gap=0)

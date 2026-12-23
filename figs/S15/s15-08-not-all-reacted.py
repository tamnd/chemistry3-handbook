"""S15, Chapter 8, fig:yld-not-all-reacted. Ten units of CaCO3 before, and what they are after a yield of 80 percent."""

from _s15 import MARK, STRUT, page
from _s15_08 import UNITS

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

BEFORE, AFTER = {"CaCO3": 10}, {"CaO": 8, "CaCO3": 2, "CO2": 8}
pt.conserved(BEFORE, AFTER)


@figure("s15-08-not-all-reacted", size=(FULL, 2.55), kind="particles",
        alt="Left, at the start: ten units of CaCO3 in two columns. Right, at the end: eight units of CaO and eight molecules of CO2 side by side, and two units of CaCO3 that have not changed.")
def f(c):
    page(c, FULL, 2.55)
    r = 0.19
    for k in range(10):
        pt.molecule(c, (1.35 + 1.9 * (k % 2), 5.3 - 1.06 * (k // 2)), "CaCO3", r=r, shapes=UNITS)
    c.arrow((4.4, 3.18), (5.7, 3.18), color=MARK, width=1.6)
    for k in range(8):
        y = 5.3 - 1.06 * (k // 2)
        pt.molecule(c, (6.9 + 1.3 * (k % 2), y), "CaO", r=r)
        pt.molecule(c, (10.3 + 1.6 * (k % 2), y), "CO2", r=r)
    for k in range(2):
        pt.molecule(c, (6.95 + 1.9 * k, 5.3 - 1.06 * 4), "CaCO3", r=r, shapes=UNITS)
    c.text((2.3, 5.98), STRUT + r"10 CaCO$_3$")
    c.text((7.5, 5.98), STRUT + "8 CaO, the lime")
    c.text((11.1, 5.98), STRUT + r"8 CO$_2$, the gas")
    c.text((9.95, 1.06), STRUT + r"2 CaCO$_3$, not changed", pos="right")
    c.text((2.3, 0.25), "at the start", color="mutedtext")
    c.text((9.2, 0.25), "at the end", color="mutedtext")

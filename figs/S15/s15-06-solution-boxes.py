"""S15, Chapter 6, fig:lou-solution-boxes. The boxes of two problems: the first parted into two equal groups, the second drawn."""

from _s15 import MARK, page
from _s15_06 import eq, mol, write

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

eq("4 CO + 2 O2 -> 4 CO2")


@figure("s15-06-solution-boxes", size=(FULL, 2.05), kind="drawing",
        alt="Left: a box with two molecules of N2 and four of O2, parted by a dashed line into two equal groups, and a box with four molecules of NO2, parted in the same way. The equation is N2 plus 2 O2 to 2 NO2. "
            "Right: a box with four molecules of CO and two of O2, and a box with four molecules of CO2. The equation is 2 CO plus O2 to 2 CO2.")
def f(c):
    page(c, FULL, 2.05)
    for x in (0.2, 3.5, 7.2, 10.5):
        ch.box(c, x, 1.2, x + 2.75, 4.3)
    for x in (3.0, 10.0):
        c.arrow((x + 0.02, 2.75), (x + 0.44, 2.75), color=MARK, width=1.3)
    for x in (0.2, 3.5):
        c.segment((x, 2.75), (x + 2.75, 2.75), color=MARK, width=1.0, dash="dashed")
    for y in (3.52, 1.98):
        mol(c, 0.95, y, "N2", 0.23)
        mol(c, 2.15, y + 0.33, "O2", 0.23)
        mol(c, 2.15, y - 0.33, "O2", 0.23)
        for u in (4.2, 5.55):
            mol(c, u, y, "NO2", 0.23)
    for k in range(4):
        mol(c, 7.95 + 1.25 * (k % 2), 3.85 - 0.75 * (k // 2), "CO", 0.23)
        mol(c, 11.2 + 1.3 * (k % 2), 3.4 - 1.3 * (k // 2), "CO2", 0.21, 20 if k % 2 else -15)
    for u in (7.95, 9.2):
        mol(c, u, 1.75, "O2", 0.23)
    write(c, 3.2, 0.6, eq("N2 + 2 O2 -> 2 NO2"), "")
    write(c, 10.2, 0.6, eq("2 CO + O2 -> 2 CO2"), "")
    c.text((3.2, 4.75), "two equal groups", color=MARK)
    c.text((10.2, 4.75), "six molecules become four", color=MARK)

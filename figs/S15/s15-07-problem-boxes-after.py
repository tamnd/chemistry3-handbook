"""S15, Chapter 7, fig:run-problem-boxes-after. Five H2 and three Cl2, and four boxes after the reaction."""

from _s15 import MARK, STRUT, page
from _s15_06 import group
from _s15_07 import AFTER, after_box

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("s15-07-problem-boxes-after", size=(FULL, 2.85), kind="drawing",
        alt="Left, before: a box with five molecules of H2 and three of Cl2. Right four boxes. A: six HCl. B: six HCl and two H2. C: three HCl and two H2. D: ten HCl.")
def f(c):
    page(c, FULL, 2.85)
    ch.box(c, 0.2, 1.6, 4.3, 5.4)
    group(c, 1.15, 3.5, "H2", 5, 0.25, 1, dy=0.68)
    group(c, 3.1, 3.5, "Cl2", 3, 0.25, 1, dy=0.95)
    c.text((2.25, 5.8), STRUT + "before", color=MARK)
    c.arrow((4.45, 3.5), (5.05, 3.5), color=MARK, width=1.5)
    for k, name in enumerate("ABCD"):
        x, y = 5.75 + 4.05 * (k % 2), 3.85 - 3.5 * (k // 2)
        after_box(c, x, y, *AFTER[name])
        c.text((x - 0.3, y + 1.4), STRUT + name, color=MARK, size="large")

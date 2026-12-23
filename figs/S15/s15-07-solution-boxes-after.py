"""S15, Chapter 7, fig:run-solution-boxes-after. The four boxes with the count of their atoms."""

from _s15 import MARK, STRUT, page
from _s15_06 import cross, tick
from _s15_07 import AFTER, after_box

from chb.figlib import FULL, figure


@figure("s15-07-solution-boxes-after", size=(FULL, 3.05), kind="drawing",
        alt="The four boxes with their atoms. A: 6 H and 6 Cl, wrong. B: 10 H and 6 Cl, right. C: 7 H and 3 Cl, wrong. D: 10 H and 10 Cl, wrong.")
def f(c):
    page(c, FULL, 3.05)
    for k, name in enumerate("ABCD"):
        x, y = 0.75 + 6.65 * (k % 2), 4.45 - 3.9 * (k // 2)
        hcl, h2 = AFTER[name]
        after_box(c, x, y, hcl, h2)
        c.text((x - 0.35, y + 1.4), STRUT + name, color=MARK, size="large")
        right = (hcl + 2 * h2, hcl) == (10, 6)
        c.text((x + 1.45, y - 0.3), STRUT + f"{hcl + 2 * h2} H and {hcl} Cl")
        (tick if right else cross)(c, x + 3.35, y - 0.3, 0.14)
        assert right == (name == "B")

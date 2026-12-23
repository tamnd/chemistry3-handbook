"""S15, Chapter 8, fig:yld-check-too-much. Four groups and one promise."""

from _s15 import MARK, STRUT, page
from _s15_08 import MADE, rect

from chb.figlib import FULL, figure

GOT = (2.21, 2.46, 2.60, 1.98)
assert f"{2.60 / 2.50:.2f}" == "1.04" and sum(g > 2.50 for g in GOT) == 1
K = 1.3                                           # cm on the page for 1 g


@figure("s15-08-check-too-much", size=(FULL, 1.85), kind="graph",
        alt="Four bars and a dashed line for the promise at 2.50 g. Group 1 has 2.21 g, group 2 has 2.46 g, group 3 has 2.60 g and group 4 has 1.98 g.")
def f(c):
    page(c, FULL, 1.85)
    for k, g in enumerate(GOT):
        x = 2.0 + 2.5 * k
        rect(c, x - 0.65, 0.75, x + 0.65, 0.75 + g * K, MADE)
        c.text((x, 0.75 + 1.0 * K), STRUT + f"{g:.2f} g", size="large")
        c.text((x, 0.38), STRUT + f"group {k + 1}")
    c.segment((0.6, 0.75), (11.2, 0.75), width=1.0)
    y = 0.75 + 2.50 * K
    c.segment((0.6, y), (11.0, y), color=MARK, width=1.5, dash="dashed")
    c.text((11.1, y + 0.2), "promise:", pos="right", color=MARK)
    c.text((11.1, y - 0.24), "2.50 g", pos="right", color=MARK)

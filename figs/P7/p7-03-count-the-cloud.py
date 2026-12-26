"""P7, Chapter 3, fig:com-count-the-cloud. A hundred pictures of the ball, sorted by their charge."""

import math

from _p7 import STRUT, page, tint
from _p7_03 import inside, thick
from _p7_numbers import N_A

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

EACH = 4 / 3 * math.pi * (3.04e-9) ** 3 * 10 * N_A
MORE = inside(1) / 2
assert round(EACH, 2) == 0.71 and round(thick(0.01), 2) == 3.04


def chance(k, mean):
    return math.exp(-mean) * mean**k / math.factorial(k)


SEEN = {d: 100 * sum(chance(k + d, EACH + MORE) * chance(k, EACH - MORE) for k in range(25) if k + d >= 0) for d in range(-3, 6)}
EMPTY = 100 * chance(0, EACH + MORE) * chance(0, EACH - MORE)
assert [round(v) for v in SEEN.values()] == [1, 5, 18, 37, 26, 10, 3, 1, 0] and round(EMPTY) == 24
assert round(sum(v for d, v in SEEN.items() if d < 0)) == 23


@figure("p7-03-count-the-cloud", size=(FULL, 2.7), kind="graph",
        alt="Bars for a hundred pictures, sorted by the minus ions minus the plus ions in the ball: 1 at -3, 5 at -2, 18 at -1, 37 at 0, 26 at "
            "+1, 10 at +2, 3 at +3, 1 at +4. The bar at 0 has a white part of 24 for the empty balls. A line marks the mean at 0.26.")
def count(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (-3.6, 4.6), (0, 42), box=(1.3, 1.25, 12.8, 5.9))
    f.axes("", "", "", "", xticks=range(-3, 5), xticklabels=["-3", "-2", "-1", "0", "+1", "+2", "+3", "+4"], yticks=(0, 10, 20, 30, 40), over=0.2)
    c.text((7.05, 0.45), STRUT + "surplus of minus ions in the ball")
    c.text((0.55, 6.35), STRUT + "pictures of a hundred", pos="right", gap=0)
    for d in range(-3, 5):
        v = SEEN[d]
        c.path([f(d - 0.36, 0), f(d + 0.36, 0), f(d + 0.36, v), f(d - 0.36, v)], closed=True, width=0.7, fill=tint("accent", 0.55))
        c.text(f(d, v), STRUT + f"{v:.0f}", pos="above", gap=1)
    c.path([f(-0.36, 0), f(0.36, 0), f(0.36, EMPTY), f(-0.36, EMPTY)], closed=True, width=0.7, fill="white")
    c.text(f(0, 14), STRUT + "empty")
    c.text(f(0, 9), "24")
    mean = inside(1)
    c.segment(f(mean, EMPTY + 0.6), f(mean, 41.5), color="ink", width=1.1, dash="dashed")
    c.text(f(0.42, 40), STRUT + "the mean of all pictures: 0.26", pos="right", gap=0)
    c.text(f(-2.2, 27), STRUT + "plus in the majority: 23")
    c.text(f(2.75, 27), STRUT + "minus in the majority: 40")

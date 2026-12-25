"""T1, Chapter 7, check question. Three points in one lens, and three tanks."""

from _t1 import page, words
from _t1_07 import GREY, lens, layers, tank
from _t1_08 import dot

from chb.figlib import FULL, figure

H = 2.95
P = {1: 4.9, 2: 4.2, 3: 3.5}                      # bar, all at the share one half
BETA = {}
for _n, _p in P.items():
    _x, _y = layers(_p)
    BETA[_n] = (0.5 - _x) / (_y - _x)
assert BETA[1] < 0.2 and 0.45 < BETA[2] < 0.55 and BETA[3] > 0.8


@figure("t1-07-check-lens", size=(FULL, H), kind="graph",
        alt="On the left a lens in a plane of pressure against the share of propane, with three points one above the other at the share one half. Point 1 is just under the upper line, point 2 in the middle and point 3 just above the lower curve. On the right three tanks A, B and C: A is nearly empty of liquid, B is nearly full of liquid, C is half full.")
def way(c):
    page(c, FULL, H)
    at = lens(c, (0.9, 1.3, 7.4, 6.5), ylim=(1.8, 8.6), xticks=(0, 0.5, 1), yticks=())
    for n, p in P.items():
        dot(c, at(0.5, p), "ink", 0.11)
        words(c, at(0.5, p)[0] + (0.32 if n == 1 else -0.32), at(0, p)[1], str(n))
    for k, (name, level) in enumerate((("A", 0.07), ("B", 0.9), ("C", 0.5))):
        x = 8.45 + 1.75 * k
        tank(c, x, 2.1, x + 1.35, 4.9, level, r=0.25)
        words(c, x + 0.67, 5.3, name)
    words(c, 10.87, 1.5, "the line is the top of the liquid", colour=GREY)

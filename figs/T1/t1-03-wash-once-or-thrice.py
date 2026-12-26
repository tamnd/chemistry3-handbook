"""T1, Chapter 3, Section 5. The salt that stays after one wash and after three equal ones."""

import math

from _t1 import MASS, SUGAR, page, words
from _t1_03 import plot

from chb.figlib import FULL, figure

H = 2.8
once = lambda v: 100 * 0.1 / (0.1 + v)
thrice = lambda v: 100 * (0.1 / (0.1 + v / 3)) ** 3
assert (f"{once(1):.1f}", f"{thrice(1):.1f}", f"{once(3):.1f}", f"{thrice(3):.3f}") == ("9.1", "1.2", "3.2", "0.075")


@figure("t1-03-wash-once-or-thrice", size=(FULL, H), kind="graph",
        alt="A graph of the percentage of salt that stays against the litres of water, from 0 to 3. The scale upwards has steps of a factor of ten, from 0.01 to 100. Both curves begin at 100. The curve for one wash falls to 9.1 at 1 litre and 3.2 at 3 litres. The curve for three equal washes falls to 1.2 at 1 litre and 0.075 at 3 litres.")
def way(c):
    page(c, FULL, H)
    lg = math.log10
    at = plot(c, (1.7, 1.3, 9.6, 6.1), (0, 3), (-2, 2), (0, 1, 2, 3), (-2, -1, 0, 1, 2), "clean water in litres", "salt that stays, in percent", grid=True, ytick=lambda v: ("0.01", "0.1", "1", "10", "100")[int(v) + 2])
    for f, colour in ((once, MASS), (thrice, SUGAR)):
        c.path([at(v, lg(f(v))) for v in (3 * (k / 120) ** 2 for k in range(121))], color=colour, width=2.4)
        for v in (1, 3):
            c.circle(at(v, lg(f(v))), 0.09, color=colour, fill="white", width=1.2)
    words(c, at(1, 0)[0] + 0.1, at(0, lg(once(1)))[1] + 0.35, "9.1", pos="right")
    words(c, at(1, 0)[0] + 0.1, at(0, lg(thrice(1)))[1] + 0.35, "1.2", pos="right")
    words(c, 9.85, at(0, lg(once(3)))[1], "one wash: 3.2", pos="right", colour=MASS)
    words(c, 9.85, at(0, lg(thrice(3)))[1], "three: 0.075", pos="right", colour=SUGAR)
    words(c, 11.4, 5.6, ["The same water,", "40 times less salt."], colour="mutedtext")

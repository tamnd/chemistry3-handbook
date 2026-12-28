"""T3, Chapter 1, fig:www-knock-in-an-engine. The pressure in a cylinder, smooth and with a knock, as a shape without numbers."""

import math

from _t3 import GREY, MASS, WRONG, page, says, words
from _t3_01 import graph
from chb.figlib import FULL, figure


@figure("t3-01-knock-in-an-engine", size=(FULL, 2.45), kind="graph",
        alt="Two curves of the pressure in a cylinder over time. The smooth one rises to a round hill and falls. The other one "
            "follows it at first and then jumps up in sharp spikes near the top, with the word knock beside it. The axes have no "
            "numbers.")
def views(c):
    page(c, FULL, 2.45)
    f = graph(c, (0.9, 1.05, 12.6, 5.2), (0, 10), (0, 10), (), (), "time", "pressure", over=0.35, low=0.45, high=0.72)


    def smooth(t):
        return 1 + 5.6 * math.exp(-(((t - 5) / (1.5 if t < 5 else 2.1)) ** 2))


    def knock(t):
        return smooth(t) + (0 if t < 4.6 else 3.0 * math.exp(-(t - 4.6) / 0.85) * abs(math.cos(9.0 * (t - 4.6))))


    f.curve(smooth, 0, 10, color=MASS, width=1.8, n=300)
    f.curve(knock, 4.5, 8.4, color=WRONG, width=1.2, dash="solid", n=500)
    c.arrow(f(2.6, 4.9), f(3.35, 2.9), color=GREY, width=0.8)
    words(c, *f(1.9, 5.6), ["the spark lights", "the mixture"])
    words(c, *f(5.5, 9.0), "knock", pos="right", colour=WRONG)
    words(c, *f(7.6, 4.6), "smooth", pos="right", colour=MASS)
    says(c, 13.2, 0.2, "our drawing of the shape")

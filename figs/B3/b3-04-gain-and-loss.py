"""B3, Chapter 4, fig:rpl-gain-and-loss. The errors that stay, 1/(1 + 99 x), and the right letters that are lost, 50 x/(1000 + 50 x), when the cutting place is x times as fast as that of the race. Both axes go by factors of ten."""

import math

from _b3 import EDGE, RIGHT, WRONG, page, tint
from _b3_01 import plot, words
from chb.figlib import FULL, figure


def stay(x):
    return 1 / (1 + 99 * x)


def lost(x):
    return 50 * x / (1000 + 50 * x)


@figure("b3-04-gain-and-loss", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Two curves against the speed of the cutting place, from a tenth to a hundred times. The errors that stay fall from 9 percent to a hundredth of a percent. The right letters that are lost climb from half a percent to 83 percent. A broken line stands at one, where 1 percent of the errors stay and 5 percent of the right letters are lost.")
def gain_and_loss(c):
    page(c, FULL, 2.8)
    if round(100 * lost(1), 1) != 4.8 or stay(1) != 0.01 or round(1 / stay(10)) != 991 or round(lost(10), 2) != 0.33:
        raise ValueError("the text has other numbers")
    at = plot(c, 1.6, 1.3, 11.6, 4.95, (-1, 2), (-2, 2), (-1, 0, 1, 2), (-2, -1, 0, 1, 2), "speed of the cutting place, our enzyme = 1", "percent",
              xwords=["0.1", "1", "10", "100"], ywords=["0.01", "0.1", "1", "10", "100"])
    for f, ink in ((stay, WRONG), (lost, RIGHT)):
        c.path([at(-1 + 3 * k / 60, math.log10(100 * f(10 ** (-1 + 3 * k / 60)))) for k in range(61)], color=ink, width=2.6)
    c.segment(at(0, -2), at(0, 2), color=EDGE, width=1.0, dash="dashed")
    for f, ink in ((stay, WRONG), (lost, RIGHT)):
        c.circle(at(0, math.log10(100 * f(1))), 0.12, fill=tint(ink, 0.0), color="white", width=0.9)
    words(c, *at(0.62, -1.15), "errors that stay", colour=WRONG, pos="left")
    words(c, *at(0.75, 0.95), "right letters that are lost", colour=RIGHT, pos="right")

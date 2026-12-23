"""S15, Chapter 10, fig:lit-lab-eggshell-curve. Two invented curves, and the gas as the gap between them."""

import math

from _s15 import MARK, ONE, STRUT, TWO, page
from _s15_10 import words

from chb.figlib import FULL, figure

from chb.figlib import physics as ph


def blank(t):
    return 0.42 * t / 130


def both(t):
    return blank(t) + 0.81 * (1 - math.exp(-t / 28)) / (1 - math.exp(-130 / 28))


assert round(both(130), 2) == 1.23


@figure("s15-10-lab-eggshell-curve", size=(0.95 * FULL, 2.45), kind="graph",
        alt="Two invented curves of lost mass against time from 0 to 130 minutes. The curve of the shell cup with the pour cup rises quickly, then slowly, and ends at 1.23 g. The curve of the blank cup is a straight line that ends at 0.42 g. The gap between the two at the end is 0.81 g of gas.")
def draw(c):
    page(c, 0.95 * FULL, 2.45)
    f = ph.Frame(c, (0, 150), (0, 1.4), box=(1.5, 1.2, 12.0, 5.8))
    f.axes("", r"\text{Loss (g)}", "", "", xticks=(0, 30, 60, 90, 120), yticks=(0, 0.4, 0.8, 1.2))
    c.path([f(t, both(t)) for t in range(131)], color=ONE, width=1.8)
    c.path([f(t, blank(t)) for t in range(131)], color=TWO, width=1.8)
    c.path([f(133, 0.42), f(133, 1.23)], width=0.9, color=MARK, arrow="<->")
    c.text(f(135, 0.83), STRUT + "gas", pos="right", color=MARK)
    c.text(f(118, 0.83), STRUT + "0.81 g", color=MARK)
    c.text(f(62, 1.2), STRUT + "shell cup and pour cup", color=ONE)
    c.text(f(62, 0.33), STRUT + "blank cup", color=TWO)
    words(c, 6.75, 0.35, "Time (min)")

"""F1, Chapter 10, fig:wav-add-and-cancel. Two tones with the amplitudes 3 and 2, in step and against each other."""

import math

from _f1_10 import FIRST, SECOND, SUM, TURN

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-10-add-and-cancel", size=(FULL, 2.6), kind="graph",
        alt="Two graphs. Left: a curve of height 3 and a dashed curve of height 2 have their crests together, and the thick sum has the "
            "height 5. Right: the dashed curve has a crest where the other has a trough, and the sum has the height 1.")
def add_and_cancel(c):
    for x0, sign, height, words in ((0, 1, 5, "(a) in step"), (8.0, -1, 1, "(b) against each other")):
        f = ph.Frame(c, (0, 2), (-5, 5), box=(x0, 0, x0 + 6.0, 4.4))
        f.axes("", "s" if x0 == 0 else "", "", "", xticks=(0, 0.5, 1, 1.5, 2), xticklabels=[""] * 5, yticks=(-5, -3, 0, 3, 5), xat=0)
        c.text(f(2, 0), "time", pos="right", gap=10)
        c.curve(f.fn(lambda t: 3 * math.cos(TURN * t)), color=FIRST, width=1.2)
        c.curve(f.fn(lambda t, k=sign: 2 * k * math.cos(TURN * t)), color=SECOND, width=1.2, dash="dashed")
        c.curve(f.fn(lambda t, k=sign: (3 + 2 * k) * math.cos(TURN * t)), color=SUM, width=2.2)
        c.text(f(1, 5), words, pos="above", gap=9)
        c.text(f(2, height), f"sum, {height}", pos="right", gap=4, color=SUM)
    c.view(-0.7, 15.2, -0.2, 5.2)

"""F2, Chapter 3, fig:eha-vapour-in-a-room. exp(-A t) for 6, 8 and 12 air changes in an hour."""

import math

from _f2_03 import GLOVE, GOOD, LIQUID

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

RATES = [(6, LIQUID), (8, GOOD), (12, GLOVE)]
assert [round(60 / a, 1) for a, _ in RATES] == [10, 7.5, 5] and [round(60 * math.log(100) / a) for a, _ in RATES] == [46, 35, 23]


@figure("f2-03-vapour-in-a-room", size=(WIDE, 2.6), kind="graph", aspect="auto",
        alt="Three falling curves of the share of vapour against the time from 0 to 50 minutes. All start at 100 percent. Rings on the dashed line at 37 percent stand at 5, 7.5 "
            "and 10 minutes, for 12, 8 and 6 air changes in an hour. After 30 minutes the curves are at 5, 2 and nearly 0 percent.")
def room(c):
    f = ph.Frame(c, (0, 52), (0, 108))
    f.axes(r"\text{time in minutes}", r"\text{left, in \%}", xticks=[0, 10, 20, 30, 40, 50], yticks=[0, 20, 40, 60, 80, 100])
    c.path([f(0, 100 / math.e), f(52, 100 / math.e)], color="muted", width=0.8, dash="dashed")
    c.text(f(51.5, 100 / math.e), r"37 \%", pos="above", gap=3, color="muted")
    for a, colour in RATES:
        f.curve(lambda t, a=a: 100 * math.exp(-a * t / 60), 0, 50, color=colour)
        c.point(f(60 / a, 100 / math.e), color=colour, r=3.2, hollow=True)
    for a, colour, t, words in ((6, LIQUID, 11.5, "6 air changes in an hour"), (8, GOOD, 17, "8"), (12, GLOVE, 6.6, "12")):
        y = 100 * math.exp(-a * t / 60)
        if a == 6:
            c.text(f(7, 100 * math.exp(-0.7)), words, pos="right", gap=11, color=colour)
        elif a == 8:
            c.segment(f(t, y), f(t + 5, y + 14), color=colour, width=0.6)
            c.text(f(t + 5, y + 14), words, pos="right", gap=2, color=colour)
        else:
            c.segment(f(t, y), f(t - 3.2, y - 8), color=colour, width=0.6)
            c.text(f(t - 3.2, y - 8), words, pos="left", gap=2, color=colour)

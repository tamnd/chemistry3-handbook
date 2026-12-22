"""F1, Chapter 7, fig:req-resting-line. Tea and cold water in one slope field, with the level line between them."""

import math

from _f1_07 import A, B, C, field

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

K, ROOM = 0.030, 20.0    # 1/min and degrees Celsius: numbers of the model in the text


def rule(t, y):
    return -K * (y - ROOM)


@figure("f1-07-resting-line", size=(FULL, 3.3), kind="graph",
        alt="A slope field, time from 0 to 90 minutes and temperature from 0 to 90 degrees Celsius. Above 20 degrees the short "
            "lines fall, below it they rise, and at 20 degrees they are level. A curve from 85 degrees falls and a curve from 5 "
            "degrees rises, both toward the level line.")
def resting_line(c):
    assert (round(rule(0, 85), 2), round(rule(0, 5), 2)) == (-1.95, 0.45)
    f = ph.Frame(c, (0, 90), (0, 90), box=(0, 0, 17.4, 8.4))
    f.axes("t", "", "min", "", xticks=range(0, 91, 15), yticks=(0, 5, 20, 40, 60, 85), over=0.4)
    c.text((0.3, 9.0), "temperature (°C)", pos="right", gap=0)
    field(c, f, rule, [2.8 + 5 * i for i in range(18)], [4, 12, 28, 36, 44, 52, 60, 68, 76, 84])
    c.segment(f(0, ROOM), f(90, ROOM), color=C, width=1.6)
    for start, colour, words in ((85, B, "tea"), (5, A, "cold water")):
        c.curve(f.fn(lambda t, start=start: ROOM + (start - ROOM) * math.exp(-K * t)), color=colour, width=1.7)
        c.points([f(0, start)], color=colour, r=3)
    for x0, x1, y0, y1 in ((12.4, 18.6, 65, 71.5), (16.4, 29.6, 4.2, 10.2)):          # paper behind the two names
        c.polygon([f(x0, y0), f(x1, y0), f(x1, y1), f(x0, y1)], fill="white", color="none", width=0)
    c.text(f(13, 68), "tea", pos="right", gap=0, color=B)
    c.text(f(17, 7.6), "cold water", pos="right", gap=0, color=A)
    c.text(f(91, ROOM), "room", pos="right", gap=0, color=C)
    c.view(-1.1, 19.5, -0.9, 9.5)

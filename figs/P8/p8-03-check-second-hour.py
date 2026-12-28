from _p8_03 import GREY, STRUT, dot, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"


@figure("p8-03-check-second-hour", size=(0.85 * FULL, 2.2), kind="graph",
        alt="Height of the front in millimetres against the time in minutes. Points lie at 0 and 0, at 4 minutes and 30 millimetres, and at 9 "
            "minutes and 45 millimetres. A dashed line with a question mark stands at 36 minutes.")
def second(c):
    page(c, 0.85 * FULL, 2.2)
    f = ph.Frame(c, (0, 40), (0, 100), box=(1.2, 1.0, 9.6, 4.75))
    f.axes(r"\text{min}", r"\text{height, mm}", xticks=[0, 4, 9, 16, 25, 36], yticks=[0, 20, 40, 60, 80, 100])
    for t, h in ((0, 0), (4, 30), (9, 45)):
        dot(c, f(t, h), r=0.1)
    c.segment(f(36, 0), f(36, 100), color=GREY, width=1.1, dash="dashed")
    x, y = f(36, 78)
    c.text((x + 0.2, y), STRUT + "?", pos="right")

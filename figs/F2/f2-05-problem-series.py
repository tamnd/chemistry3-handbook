"""F2, Chapter 5, fig:mak-problem-series. Five blues from one stock, and one that is wrong. The numbers are invented for the problem."""

from _f2_05 import WATER, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

STOCK = (2, 4, 6, 8, 10)
SHOWN = (0.121, 0.239, 0.301, 0.482, 0.599)
EACH = [s / v for s, v in zip(SHOWN, STOCK, strict=True)]
GOOD = (EACH[0] + EACH[1] + EACH[3] + EACH[4]) / 4
assert abs(GOOD - 0.0601) < 0.0001 and abs(SHOWN[2] / GOOD - 5.0) < 0.02


@figure("f2-05-problem-series", size=(WIDE, 3.0), kind="graph",
        alt="The number of the sensor against the volume of the stock, for five flasks: 0.121 at 2 mL, 0.239 at 4 mL, 0.301 at 6 mL, 0.482 at 8 mL and 0.599 at 10 mL. "
            "Over the graph are five cups with a blue that gets stronger.")
def series(c):
    f = ph.Frame(c, (0, 11.2), (0, 0.7), box=(0, 0, 9.0, 4.6))
    f.axes("", "", "", "", xticks=(0, 2, 4, 6, 8, 10), yticks=(0, 0.2, 0.4, 0.6))
    c.text((f(5.6, 0)[0], -0.75), "stock in the flask of 100 mL, in mL", pos="below")
    c.text((-0.2, 5.1), "number", pos="left", gap=0)
    for v, s in zip(STOCK, SHOWN, strict=True):
        c.circle(f(v, s), 0.11, fill=WATER, color=WATER)
        x, y = f(v, 0)[0], 5.0
        c.path([(x - 0.42, y), (x + 0.42, y), (x + 0.42, y + 0.75), (x - 0.42, y + 0.75)], closed=True, color=None, fill=tint(WATER, 1 - 1.35 * s))
        c.path([(x - 0.42, y + 1.0), (x - 0.42, y), (x + 0.42, y), (x + 0.42, y + 1.0)], width=0.9)

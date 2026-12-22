"""F1, Chapter 7, fig:req-prob-tea. The same tea and the same milk in two orders, for exr:req-milk."""

import math

from _f1_07 import A, B

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

K, ROOM, TEA, MILK = 0.030, 20, 85, 5


def mix(x):
    """200 mL of tea at x degrees with 40 mL of milk at 5 degrees."""
    return (200 * x + 40 * MILK) / 240


def cool(x, t):
    return ROOM + (x - ROOM) * math.exp(-K * t)


NOW, LAST = mix(TEA), cool(TEA, 10)
assert [round(v, 1) for v in (NOW, cool(NOW, 10), LAST, mix(LAST))] == [71.7, 58.3, 68.2, 57.6]


@figure("f1-07-prob-tea", size=(FULL, 3.2), kind="graph",
        alt="Temperature in degrees Celsius against the time from 0 to 10 minutes. Milk now: a drop from 85 to 72 at once, then a slow fall to 58.3. Milk last: "
            "a fall from 85 to 68, then a drop to 57.6 at ten minutes.")
def prob_tea(c):
    f = ph.Frame(c, (0, 10), (50, 90), box=(0, 0, 14.0, 7.0))
    f.axes("t", "", "min", "", xticks=(0, 2, 4, 6, 8, 10), yticks=(50, 60, 70, 80, 90), over=0.3)
    c.curve(f.fn(lambda t: cool(NOW, t)), color=B, width=1.9)
    c.curve(f.fn(lambda t: cool(TEA, t)), color=A, width=1.9)
    c.arrow(f(0.06, TEA), f(0.06, NOW + 0.4), color=B, width=1.6)
    c.arrow(f(10, LAST), f(10, mix(LAST) + 0.5), color=A, width=1.6)
    c.points([f(0, TEA)], color="ink", r=3)
    c.points([f(10, cool(NOW, 10))], color=B, r=3)
    c.points([f(10, mix(LAST))], color=A, r=3)
    c.text(f(4.2, 79), "milk last", pos="right", gap=0, color=A)
    c.text(f(3.0, 60.5), "milk now", pos="right", gap=0, color=B)
    c.text(f(10.35, 59.4), "58.3 °C, milk now", pos="right", gap=0, color=B)
    c.text(f(10.35, 55.8), "57.6 °C, milk last", pos="right", gap=0, color=A)
    c.text((0, 7.8), "temperature in °C", pos="right", gap=0)
    c.view(-1.0, 19.8, -1.2, 8.2)

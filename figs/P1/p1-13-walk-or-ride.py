"""P1, Chapter 13, fig:gas-walk-or-ride. How far a smell gets in still air and in a draught, both scales in factors of ten."""

import math

from _p1_13 import AIR, MARK

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

FREE, HITS = 66.3e-9, 6.92e9             # m and hits in a second: U.S. Standard Atmosphere 1976, sea level
DRAUGHT = 0.10                           # m/s


def walk(t):
    """The distance along a closed tube in m: flights of different lengths, and one direction of three."""
    return FREE * math.sqrt(2 * HITS * t / 3)


def takes(d):
    return 3 * d * d / (2 * HITS * FREE ** 2)


assert 7 * 60 < takes(0.1) < 11 * 60 and 12 < takes(1) / 3600 < 16 and 5 / DRAUGHT == 50
TICKS = ((1, "1 s"), (60, "1 min"), (3600, "1 h"), (86400, "1 day"))
UP = ((0.001, "1 mm"), (0.01, "1 cm"), (0.1, "10 cm"), (1, "1 m"), (5, "5 m"))


@figure("p1-13-walk-or-ride", size=(FULL, 2.8), kind="graph",
        alt="Distance against time, both in steps of ten. The line of the draught passes 10 centimetres after one second and "
            "5 metres after 50 seconds. The line of the walk through still air is half as steep: 10 centimetres after about 8 "
            "minutes, 1 metre after about 14 hours.")
def walk_or_ride(c):
    c.aspect = "auto"
    lg = math.log10
    f = ph.Frame(c, (-0.1, 5.3), (-3, 0.95), box=(0, 0, 8.6, 4.6))
    f.axes("", "", "", "", xticks=[lg(t) for t, _ in TICKS], xticklabels=["" for _ in TICKS], yticks=[lg(d) for d, _ in UP],
           yticklabels=["" for _ in UP], grid=False)
    for t, words in TICKS:
        c.text(f(lg(t), -3), words, pos="below", gap=6)
    for d, words in UP:
        c.text(f(-0.1, lg(d)), words, pos="left", gap=6)
    c.path([f(-0.1, lg(DRAUGHT) - 0.1), f(lg(50), lg(5))], color=MARK, width=1.8)
    c.path([f(-0.1, lg(walk(10 ** -0.1))), f(5.3, lg(walk(10 ** 5.3)))], color=AIR, width=1.8)
    c.point(f(lg(50), lg(5)), r=2.6, color=MARK)
    c.text(f(lg(50), lg(5)), "riding on a draught: 50 s", pos="above right", color=MARK, gap=4)
    for d, words in ((0.1, "8 minutes"), (1, "14 hours")):
        c.point(f(lg(takes(d)), lg(d)), r=2.6, color=AIR)
        c.text(f(lg(takes(d)), lg(d)), words, pos="above left", color=AIR, gap=3)
    c.text(f(2.75, -1.75), "walking in still air", pos="right", color=AIR, gap=2)
    assert round(takes(0.1) / 60) == 8 and round(takes(1) / 3600) == 14

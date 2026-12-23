"""E1, Chapter 11, fig:led-tank-or-loop. A tank that loses its water, and a loop that loses only energy."""

from _e1 import MINUS, WATER, page
from _e1_11 import LIGHT, WIRE, battery, box, electron, lamp, photon, words

from chb.figlib import FULL, figure, tint


@figure("e1-11-tank-or-loop", size=(FULL, 2.3), kind="drawing",
        alt="Left: a tank of water with a tap; the water runs out and is gone. Right: a battery and a lamp in a closed loop of wire. Eight electrons "
            "go round, out at the minus end, through the lamp and back in at the plus end. Only light leaves the loop.")
def tank_or_loop(c):
    page(c, FULL, 2.3)
    words(c, 2.4, 5.55, "a tank")
    box(c, 0.9, 2.6, 3.3, 5.0, fill="white", width=1.2)
    box(c, 0.95, 2.65, 3.25, 3.7, fill=tint(WATER, 0.55), color=None)
    c.segment((0.95, 3.7), (3.25, 3.7), color=WATER, width=1.0)
    c.segment((0.95, 4.7), (3.25, 4.7), color="muted", width=0.6, dash="dashed")
    box(c, 3.3, 2.75, 4.0, 3.0, fill="#C9CED6", width=0.8)
    c.path([(3.75, 2.75), (3.95, 2.75), (3.98, 1.0), (3.72, 1.0)], closed=True, color=None, fill=tint(WATER, 0.5))
    c.path([(3.0, 0.95), (4.7, 0.95), (4.5, 0.82), (3.2, 0.82)], closed=True, color=None, fill=tint(WATER, 0.5))
    words(c, 1.45, 1.4, ["the water leaves", "and is gone"])
    c.segment((5.55, 0.5), (5.55, 5.6), color="light", width=0.8)
    words(c, 9.6, 5.55, "a loop")
    x0, x1, y0, y1 = 6.6, 11.2, 1.75, 4.75
    c.path([(x0 + 1.4, y0), (x0, y0), (x0, y1), (x1, y1), (x1, 3.98)], color=WIRE, width=1.6)
    c.path([(x1, 2.5), (x1, y0), (x0 + 3.2, y0)], color=WIRE, width=1.6)
    battery(c, 8.0, y0 - 0.32, 9.7, y0 + 0.32)
    c.label((8.28, y0), "-", pos="center")
    c.label((9.42, y0), "+", pos="center")
    words(c, 8.85, 0.95, "the battery pushes")
    lamp(c, x1, 3.45, 0.85, on=True)
    for p in ((7.3, y0), (x0, 2.7), (x0, 3.8), (7.5, y1), (8.9, y1), (10.3, y1), (x1, 2.1), (10.3, y0)):
        electron(c, p, 0.15)
    c.arrow((x0 - 0.32, 2.5), (x0 - 0.32, 4.0), color=MINUS, width=1.1)
    c.arrow((8.2, y1 + 0.3), (9.9, y1 + 0.3), color=MINUS, width=1.1)
    words(c, 8.75, 3.3, ["as many come back", "as go out"])
    photon(c, (12.1, 3.75), (13.3, 4.5), LIGHT["warm"], waves=4)
    photon(c, (12.1, 3.15), (13.3, 2.6), LIGHT["warm"], waves=4)
    words(c, 12.45, 1.6, ["energy", "leaves"])

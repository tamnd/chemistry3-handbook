"""F2, Chapter 10, fig:mel-ice-curve. The curves that the home lab should give, computed from the law and from the heat that melting takes."""

import math

from _f2_10 import GAS, MELT, STRANGER

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

ICE, WATER = 150.0, 50.0   # g
POWER = 10.0               # W from the room, chosen


def slush(salt, minutes):
    """The temperature in °C and the grams of liquid. The ice that melts takes the heat of the room and of everything that cools down."""
    ions = 2 * salt / 58.44

    def rest(w):
        return 1 / (1 / 273.15 - GAS * math.log(1 - ions / (ions + w / 18.015)) / 6010) - 273.15

    lo, hi = WATER, WATER + ICE
    for _ in range(60):
        w = (lo + hi) / 2
        cooled = (4.2 * w + 2.1 * (ICE + WATER - w)) * (0 - rest(w))
        lo, hi = (w, hi) if 333.5 * (w - WATER) < 60 * POWER * minutes + cooled else (lo, w)
    return rest(w), w + salt


assert [round(v, 1) for v in (*slush(5, 0), *slush(5, 10))] == [-5.2, 63.5, -4.1, 80.1]
assert [round(v, 1) for v in (*slush(10, 0), *slush(10, 10))] == [-9.0, 75.1, -7.4, 91.0]


@figure("f2-10-ice-slush-and-salt", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="Three computed curves of temperature over ten minutes. Without salt it stays at 0 degrees Celsius. With 5 grams of salt it starts at minus 5.2 and climbs to minus 4.1 "
            "degrees. With 10 grams it starts at minus 9.0 and climbs to minus 7.4 degrees.")
def curves(c):
    f = ph.Frame(c, (0, 10), (-10, 1))
    f.axes(r"\text{time / min}", r"\text{temperature / °C}", xticks=[0, 2, 4, 6, 8, 10], yticks=[-10, -8, -6, -4, -2, 0], over=(0.7, 0.5))
    for salt, colour, words, at in ((0, MELT, "ice and water", -0.75), (5, STRANGER, "5 g of salt", -3.9), (10, STRANGER, "10 g of salt", -7.45)):
        f.curve(lambda m, s=salt: slush(s, m)[0] if s else 0.0, 0, 10, color=colour, width=1.8)
        c.text(f(4.9, at), words, gap=0, size="small", color=colour)

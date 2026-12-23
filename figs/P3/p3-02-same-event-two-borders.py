"""P3, Chapter 2, fig:acc-fan. A fan of 40 W for one hour in a closed room, with the border around the fan and around the room."""

from math import cos, pi, sin

from _p3 import STOCK, STRUT, page, tint
from _p3_border import balance, border, crossing

from chb.figlib import FULL, figure

W, H = FULL, 2.75
KJ = 40 * 3600 / 1000
assert KJ == 144
balance([KJ, -KJ], 0)


def fan(c, x, y, s=1.0):
    c.segment((x, y - 0.95 * s), (x, y - 0.45 * s), color="ink", width=2.0)
    c.segment((x - 0.4 * s, y - 0.95 * s), (x + 0.4 * s, y - 0.95 * s), color="ink", width=2.4)
    c.circle((x, y), 0.55 * s, color="ink", width=1.1, fill="white")
    for k in range(3):
        a = 2 * pi * k / 3 + 0.4
        c.path([(x, y), (x + 0.45 * s * cos(a - 0.35), y + 0.45 * s * sin(a - 0.35)), (x + 0.45 * s * cos(a + 0.35), y + 0.45 * s * sin(a + 0.35))], color=STOCK, width=0.7, fill=tint(STOCK, 0.6), closed=True)
    c.circle((x, y), 0.07 * s, color="ink", fill="ink", n=14)


@figure("p3-02-same-event-two-borders", size=(W, H), kind="drawing",
        alt="Left: the border runs around the fan. Electric work of 144 kilojoules comes in, and the same amount goes out with moving air and warmth, so the stock of the fan does not change. Right: the border runs around the "
            "whole closed room with the fan and a bed. Electric work of 144 kilojoules comes in, nothing goes out, and the stock of the room grows by 144 kilojoules.")
def two_borders(c):
    page(c, W, H)
    s = border(c, 3.05, 3.35, 2.1, 3.0, name="the fan")
    fan(c, 3.05, 3.75)
    c.text((3.05, 2.25), r"$\Delta U = 0$")
    crossing(c, s, "left", "work", KJ, length=1.35, words="in")
    crossing(c, s, "right", "work", -KJ, length=1.35, words="out")
    c.text((3.05, 1.3), STRUT + "in: 144 kJ from the wall")
    c.text((3.05, 0.8), STRUT + "out: 144 kJ as wind and warmth")
    r = border(c, 10.35, 3.55, 5.2, 3.5, name="the closed room")
    fan(c, 8.7, 3.75, 0.9)
    c.path([(10.4, 2.9), (12.4, 2.9), (12.4, 3.5)], color=STOCK, width=2.0)
    c.segment((10.4, 2.65), (10.4, 3.2), color=STOCK, width=2.0)
    c.segment((12.4, 2.65), (12.4, 3.0), color=STOCK, width=2.0)
    for k in range(3):
        c.arrow((9.45, 4.1 + 0.25 * k), (10.3, 4.1 + 0.25 * k), color="muted", width=0.8)
    c.text((10.75, 2.2), r"$\Delta U = +144$ kJ")
    crossing(c, r, "left", "work", KJ, length=1.0, words="in", at=0.1)
    c.text((10.35, 1.3), STRUT + "in: 144 kJ from the wall")
    c.text((10.35, 0.8), STRUT + "out: nothing, so the air gets warmer")

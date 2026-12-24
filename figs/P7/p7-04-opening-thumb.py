"""P7, Chapter 4, fig:lay-opening-thumb. One farad in a disc, and one farad in plastic film."""

import math

from _p7 import STRUT, page, tint
from _p7_numbers import EPS_0

from chb.figlib import FULL, figure, photo

COLOURS = "real"
THICK, EPS = 0.7e-6, 3.3                                                   # m, and the permittivity of polyester
FILM = THICK / (EPS * EPS_0)                                               # m^2 for one farad
PITCH = (105.0, 68.0)                                                      # m, a football pitch
LITRES = 1000 * FILM * THICK
assert round(FILM, -3) == 24000 and round(FILM / (PITCH[0] * PITCH[1]), 1) == 3.4 and round(LITRES) == 17


@figure("p7-04-opening-thumb", size=(FULL, 2.6), kind="photograph",
        alt="Left: a photograph of a black disc on two metal feet, marked 5.5V 1.0F, in front of a tape. The disc is about 2 centimetres wide. "
            "Right: three football pitches and a part of a fourth, with the words 24,000 square metres of film, and a barrel of 17 litres "
            "with a small black disc beside it on the same scale.")
def opening(c):
    page(c, FULL, 2.6)
    photo.show(c, photo.read("photos/one-farad-disc"), width=5.75, at=(0.1, 6.45))
    c.text((9.1, 5.1), STRUT + "one farad in film, 0.7 µm thick")
    k = 1.55 / PITCH[0]
    x, y, left = 6.35, 3.75, FILM / (PITCH[0] * PITCH[1])
    while left > 0:
        part = min(1.0, left)
        w, h = 1.55 * part, k * PITCH[1]
        c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, width=0.8, fill=tint("#2E7D4F", 0.75))
        if part == 1:
            c.segment((x + w / 2, y), (x + w / 2, y + h), width=0.5, color="muted")
            c.circle((x + w / 2, y + h / 2), 0.14, width=0.5, color="muted")
        x, left = x + 1.7, left - part
    c.text((9.3, 3.35), STRUT + "24,000 m² of film: more than three pitches")
    d, high = 24.0, 1000 * LITRES / (math.pi * 144)                        # cm: a barrel 24 cm wide
    s = 2.0 / high
    x0, x1, y0, y1 = 8.0, 8.0 + s * d, 0.35, 2.35
    r = 0.13

    def lid(yy, a0, a1):
        xm, w = (x0 + x1) / 2, (x1 - x0) / 2
        return [(xm + w * math.cos(math.radians(a0 + (a1 - a0) * j / 40)), yy + r * math.sin(math.radians(a0 + (a1 - a0) * j / 40))) for j in range(41)]
    c.path([*lid(y0, 180, 360), *lid(y1, 0, 180)], closed=True, width=0.9, fill=tint("#2E7D4F", 0.75))
    c.path(lid(y1, 0, 360), closed=True, width=0.9, fill="white")
    c.path([(6.95, y0 - 0.1), (6.95 + 2.2 * s, y0 - 0.1), (6.95 + 2.2 * s, y0 - 0.1 + 0.7 * s), (6.95, y0 - 0.1 + 0.7 * s)], closed=True, width=0.8, fill="ink")
    c.text((7.05, 0.45), STRUT + "disc", pos="above", gap=1)
    c.text((x1 + 0.2, 1.7), STRUT + "17 litres of plastic,", pos="right", gap=0)
    c.text((x1 + 0.2, 1.25), STRUT + "on one scale", pos="right", gap=0)
    c.text((x1 + 0.2, 0.8), STRUT + "with the disc", pos="right", gap=0)

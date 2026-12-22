"""P2, Chapter 4, fig:why-living-balance. What a day of food gives to the entropy of the room, and what freezing would take."""

import math

from _p2_04 import S_DAY, S_FREEZE, SURR, WATER

from chb.figlib import BACK, FULL, figure, tint

SKIN = "accent"


def person(c, x, y):
    """A person who sits on a chair and reads, seen from the side."""
    c.path([(x - 0.75, y + 2.3), (x - 0.6, y + 0.85), (x + 0.75, y + 0.85), (x + 0.75, y - 0.1)], color="muted", width=1.6)
    c.segment((x - 0.6, y + 0.85), (x - 0.7, y - 0.1), color="muted", width=1.6)
    c.path([(x - 0.35, y + 2.25), (x - 0.25, y + 1.12), (x + 0.85, y + 1.12), (x + 1.0, y + 0.05), (x + 1.35, y + 0.0)],
           color=SKIN, width=9)
    c.path([(x - 0.3, y + 2.05), (x + 0.35, y + 1.55), (x + 0.95, y + 1.8)], color=SKIN, width=4)
    c.circle((x - 0.28, y + 2.72), 0.34, color=SKIN, fill=tint(SKIN, 0.5))
    c.path([(x + 0.9, y + 1.75), (x + 1.15, y + 2.25)], color="ink", width=1.8)


@figure("p2-04-living-balance", size=(FULL, 2.4), kind="story",
        alt="Left, a person on a chair in a room, with food that goes in and wavy arrows of heat that go out. Right, two bars: "
            "the room gains 28.7 kilojoules per kelvin each day, and 40 kilograms of water would lose 48.8 if they froze.")
def living(c):
    c.path([(0, 0), (6.6, 0), (6.6, 4.4), (0, 4.4)], closed=True, color="muted", width=0.7, fill=tint(SURR, 0.94), layer=BACK)
    person(c, 3.0, 0.15)
    c.circle((0.75, 2.75), 0.27, color="ink", fill=tint(SURR, 0.4))
    c.path([(0.75, 3.0), (0.83, 3.25)], width=1.0)
    c.arrow((1.15, 2.8), (2.2, 2.95), width=1.1)
    c.text((0.95, 2.2), "8400 kJ")
    for x, y, a in ((3.5, 3.1, 40), (4.3, 1.7, 8), (2.05, 1.5, 180)):
        n, r = 24, 1.25
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        pts = [(r * k / n, 0.09 * math.sin(4 * math.pi * k / n)) for k in range(n + 1)]
        pts = [(x + ca * u - sa * v, y + sa * u + ca * v) for u, v in pts]
        c.path(pts, color=SURR, width=1.3)
        c.arrow(pts[-2], (x + ca * (r + 0.22), y + sa * (r + 0.22)), color=SURR, width=1.3)
    c.text((5.5, 2.45), "heat", color=SURR)
    c.text((3.3, 4.75), "a room at 20 °C", color="muted")
    k = 3.4 / S_FREEZE
    for x, v, colour, words in ((8.1, S_DAY, SURR, "28.7"), (10.7, S_FREEZE, WATER, "48.8")):
        c.path([(x, 0), (x + 1.5, 0), (x + 1.5, k * v), (x, k * v)], closed=True, color=colour, fill=tint(colour, 0.5), width=0.9)
        c.text((x + 0.75, k * v + 0.28), words)
    c.segment((7.7, 0), (12.7, 0), width=0.8)
    c.text((8.85, -0.35), "room gains")
    c.text((8.85, -0.8), "in one day")
    c.text((11.45, -0.35), "40 kg of water")
    c.text((11.45, -0.8), "loses, if frozen")
    c.text((10.2, 4.75), "entropy in kJ/K", color="muted")

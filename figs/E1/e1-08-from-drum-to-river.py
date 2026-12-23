"""E1, Chapter 8, fig:lau-river. The way of the heaps from the house through a treatment plant to the river and the sludge."""

import math

from _e1 import page, tint, water
from _e1_08 import STRUT

from chb.figlib import FILL, FULL, figure

GREY, BROWN, GREEN = "#6B7280", "#92400E", "#15803D"


@figure("e1-08-from-drum-to-river", size=(FULL, 2.55), kind="story",
        alt="A house, a tank of a treatment plant with bacteria, and a river, joined by arrows. Below the tank is a heap of sludge with zeolite, calcium and more than "
            "half of the brightener. In the tank bacteria eat the surfactants. Salts, a rest of the brightener and phosphorus that was not taken out reach the river.")
def river(c):
    page(c, FULL, 2.55)
    c.path([(0.5, 3.6), (2.6, 3.6), (2.6, 5.0), (1.55, 5.95), (0.5, 5.0)], closed=True, width=1.1, fill=tint(GREY, 0.88), layer=FILL)
    c.circle((1.55, 4.4), 0.48, width=1.0, fill="white")
    c.circle((1.55, 4.4), 0.33, color="#0284C7", width=0.8, fill=tint("#0284C7", 0.8))
    c.text((1.55, 3.2), STRUT + "house")
    c.arrow((2.8, 4.4), (4.15, 4.4), width=1.6)
    water(c, 4.35, 3.6, 8.35, 5.2)
    c.path([(4.35, 5.6), (4.35, 3.6), (8.35, 3.6), (8.35, 5.6)], width=1.3)
    c.text((6.35, 5.95), STRUT + "treatment plant")
    for i, (x, y) in enumerate(((4.8, 4.9), (5.7, 4.95), (6.7, 4.85), (7.8, 4.95), (4.85, 3.9), (5.9, 3.85), (7.0, 3.88), (7.95, 3.95))):
        a = 0.7 * i
        c.segment((x - 0.13 * math.cos(a), y - 0.13 * math.sin(a)), (x + 0.13 * math.cos(a), y + 0.13 * math.sin(a)), color=GREEN, width=4)
    c.text((6.35, 4.4), STRUT + "bacteria eat surfactants")
    c.arrow((8.55, 4.4), (9.9, 4.4), width=1.6)
    wave = [(10.1 + 0.08 * i, 4.75 + 0.1 * math.sin(0.62 * i)) for i in range(41)]
    c.path(wave + [(13.3, 3.6), (10.1, 3.6)], closed=True, color=None, fill=tint("#0284C7", 0.7), layer=FILL)
    c.path(wave, color="#0284C7", width=1.1)
    c.text((11.7, 5.95), STRUT + "river")
    c.arrow((6.35, 3.45), (6.35, 2.6), width=1.6)
    c.path([(3.6 + 0.11 * i, 0.75 + 1.75 * math.sin(math.pi * i / 50) ** 0.6) for i in range(51)], closed=True, color=BROWN, width=1.0, fill=tint(BROWN, 0.75), layer=FILL)
    for j, t in enumerate(("zeolite with calcium,", "more than half", "of the brightener")):
        c.text((6.35, 1.95 - 0.43 * j), STRUT + t)
    c.text((6.35, 0.4), STRUT + "sludge")
    for j, t in enumerate(("salts, a rest of", "the brightener, and", "phosphorus that was", "not taken out")):
        c.text((11.7, 3.15 - 0.43 * j), STRUT + t)

"""A3, Chapter 14: opening three people."""

import math

from _a3_14 import INK, METAL, bottle, page, person, tea, tint, words
from chb.figlib import FULL, figure


@figure("a3-14-opening-three-people", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Three people stand behind a counter. In front of the first stands a cup of tea, in front of the second lies a coin, "
            "and in front of the third stands a bottle. A clock on the wall shows one.")
def opening_three_people(c):
    page(c, FULL, 2.7)
    for x, colour in ((2.4, "#0F6868"), (6.6, "#B45309"), (10.8, "#86198F")):
        person(c, x, 2.6, colour, 1.35)
    c.polygon([(0.2, 0.3), (13.26, 0.3), (13.26, 1.5), (0.2, 1.5)], fill=tint("#A16207", 0.75), color="#A16207", width=1.0)
    c.polygon([(0.2, 1.5), (13.26, 1.5), (12.7, 2.6), (0.76, 2.6)], fill=tint("#A16207", 0.88), color="#A16207", width=1.0, layer=2)
    tea(c, 2.4, 1.75, 0.95)
    c.polygon([(6.6 + 0.5 * math.cos(k * math.pi / 30), 2.0 + 0.2 * math.sin(k * math.pi / 30)) for k in range(60)], fill=tint(METAL, 0.5), color=INK, width=1.2, layer=3)
    bottle(c, 10.8, 1.75, 0.95)
    for x, t in ((2.4, "How much caffeine?"), (6.6, "Is it nickel?"), (10.8, "Is the label right?")):
        words(c, x, 0.9, t)
    c.circle((8.7, 5.9), 0.62, fill="white", color=INK, width=1.3)
    for k in range(12):
        a = math.radians(30 * k)
        c.segment((8.7 + 0.5 * math.sin(a), 5.9 + 0.5 * math.cos(a)), (8.7 + 0.58 * math.sin(a), 5.9 + 0.58 * math.cos(a)), color=INK, width=0.8)
    c.segment((8.7, 5.9), (8.7, 6.36), color=INK, width=1.1)
    c.segment((8.7, 5.9), (8.7 + 0.32 * math.sin(math.radians(30)), 5.9 + 0.32 * math.cos(math.radians(30))), color=INK, width=2.0)

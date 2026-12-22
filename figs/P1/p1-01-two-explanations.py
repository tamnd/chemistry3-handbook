"""P1, Chapter 1, fig:ato-two-explanations. What smooth matter would allow, what grains allow, and what is found."""

from _p1_01 import MARK

from chb.figlib import FULL, figure, tint
from chb.figlib import chem as ch

COLOURS = "real"   # dark mode of the site keeps them


@figure("p1-01-two-explanations", size=(FULL, 2.7), kind="graph",
        alt="Three number lines for the oxygen that goes with a fixed mass of carbon, from 0 to 3. For smooth matter the "
            "whole line is shaded. For whole atoms there are places at 1, 2 and 3 with small drawings. What is found: "
            "points at 1 and 2 and nothing between them.")
def two_explanations(c):
    u = 3.0
    for y, words in ((5.2, "smooth matter\nallows"), (2.7, "whole atoms\nallow"), (0.3, "found")):
        for i, w in enumerate(words.split("\n")):
            n = len(words.split("\n"))
            c.text((-0.5, y + 0.28 * (n - 1) - 0.56 * i), w, pos="left")
        c.segment((0, y), (3.4 * u, y), width=0.9)
        for k in range(4):
            c.segment((k * u, y - 0.12), (k * u, y + 0.12), width=0.7)
    c.path([(0, 4.98), (3.4 * u, 4.98), (3.4 * u, 5.42), (0, 5.42)], closed=True, fill=tint(MARK, 0.6), color=None)
    c.text((1.7 * u, 5.85), "any amount of oxygen")
    for k in (1, 2, 3):
        c.circle((k * u, 2.7), 0.13, fill=MARK, color=MARK)
        ch.atom(c, (k * u, 3.55), "C", r=0.36, show="mark")
        for dx, dy in {1: [(0.62, 0)], 2: [(-0.62, 0), (0.62, 0)], 3: [(-0.62, 0), (0.62, 0), (0, 0.62)]}[k]:
            ch.atom(c, (k * u + dx, 3.55 + dy), "O", r=0.33, show="mark")
    for k in (1, 2):
        c.circle((k * u, 0.3), 0.17, fill="accent", color="accent")
    c.text((1.0 * u, 0.85), "1.332 g")
    c.text((2.0 * u, 0.85), "2.664 g")
    for k in range(4):
        c.text((k * u, -0.25), str(k), pos="center")
    c.text((1.7 * u, -0.85), "oxygen for 1 g of carbon, counted in portions of 1.332 g")

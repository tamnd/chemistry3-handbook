"""P1, Chapter 5, fig:lin-disc-on-the-wall. Light comes through a slit in a card, meets a disc 50 cm behind it at a right
angle, and goes back to the card. The places of two colours follow from 1600 nm between the tracks."""

import math

from _p1_05 import SHADE, colour, glass

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"   # dark mode of the site keeps them

FAR = 500.0                                                             # mm from the card to the disc
SPOTS = {w: FAR * math.tan(math.asin(w / 1600)) for w in (656.28, 486.13)}
assert [round(math.degrees(math.asin(w / 1600)), 1) for w in SPOTS] == [24.2, 17.7]
assert [round(x) for x in SPOTS.values()] == [225, 159]


@figure("p1-05-disc-on-the-wall", size=(FULL, 2.7), kind="apparatus",
        alt="Seen from above. A lamp sends light through a slit in the middle of a card. The light meets a whole disc 500 "
            "millimetres behind the card at a right angle. Beside the slit, on the card, a blue green spot appears 159 "
            "millimetres and a red spot 225 millimetres away. The angle of the red ray at the disc is 24.2 degrees.")
def disc_on_the_wall(c):
    k = 1 / 58
    disc = 2.4 + FAR * k                                                # x of the disc; the card is at x = 2.4
    cy = 2.0
    for a, b in ((-1.15, cy - 0.08), (cy + 0.08, cy + SPOTS[656.28] * k + 0.7)):
        c.polygon([(2.34, a), (2.46, a), (2.46, b), (2.34, b)], color=None, fill=SHADE)
    c.circle((0.75, cy), 0.42, color="ink", width=0.9, fill="#FFF7D6")
    c.text((0.75, cy - 0.45), "lamp", pos="below", gap=2)
    c.arrow((1.25, cy), (disc - 0.12, cy), color="ink", width=0.9)
    c.rounded_rect(disc - 0.08, cy - 1.0, disc + 0.02, cy + 1.0, 0.03, color="ink", width=0.8, fill=glass(0.6), layer=BACK)
    c.text((disc + 0.1, cy), "whole disc", pos="right", gap=4)
    for w, words in ((656.28, "red"), (486.13, "blue green")):
        y = cy + SPOTS[w] * k
        c.arrow((disc - 0.1, cy), (2.52, y), color=colour(w), width=1.3)
        c.polygon([(2.46, y - 0.1), (2.55, y - 0.1), (2.55, y + 0.1), (2.46, y + 0.1)], color=None, fill=colour(w))
        c.text((2.32, y), words, pos="left", gap=3)
    th = math.asin(656.28 / 1600)
    c.path([(disc - 0.1 - 2.1 * math.cos(th * i / 20), cy + 2.1 * math.sin(th * i / 20)) for i in range(21)], color="ink",
           width=0.6)
    c.text((disc - 2.25, cy + 0.42), "24.2°", pos="left", gap=0)
    ph.dimension(c, (2.4, -0.75), (disc - 0.05, -0.75), r"500\,\mathrm{mm}")
    c.text((2.4, cy + SPOTS[656.28] * k + 0.7), "card with a slit", pos="above", gap=3)

"""B1, Chapter 10, fig:swe-enzyme. A bent piece of a chain in a groove with a bend, and a straight piece that lies on the rim."""

import numpy as np
from _b1 import page
from _b1_10 import ALPHA, BETA, GREY, OTHER, heading, polar, say, tile
from chb.figlib import FULL, figure

H, R = 2.75, 2.35
PROTEIN = "#0F766E"


def groove(c, x, y):
    """A block with a round groove. (x, y) is the middle of the circle. Two cutting groups stand at its deepest place."""
    t = np.radians(np.linspace(-150, -30, 40))
    arc = np.column_stack([x + (R + 0.45) * np.cos(t), y + (R + 0.45) * np.sin(t)])
    side, top, low = 3.05, arc[0][1], y - R - 1.75
    c.polygon([(x - side, low), (x - side, top), *arc, (x + side, top), (x + side, low)], color=PROTEIN, width=1.0, fill="#CFE7E3")
    for s in (-1, 1):
        p = np.array([x + s * 0.62, y - R - 0.62])
        c.polygon([p, p + (s * 0.02 + 0.2, -0.5), p + (s * 0.02 - 0.2, -0.5)], color=OTHER, width=0.5, fill=OTHER)
    return top


@figure("b1-10-why-the-enzyme-stops", size=(FULL, H), kind="drawing",
        alt="Two times the same block with a round groove on top. Two red violet wedges stand at the deepest place of the groove. On the left a bent chain of six hexagons follows the groove. The link in the middle, in brown, stands exactly between the wedges. On the right a straight chain of six hexagons with blue links lies on the two edges of the groove, and its links are far above the wedges.")
def f(c):
    page(c, FULL, H)
    y = 5.2
    for x in (3.4, 10.05):
        top = groove(c, x, y)
    angles = [-90 + 22 * (k - 2.5) for k in range(6)]
    for a in angles[:-1]:
        c.circle((3.4 + R * np.cos(np.radians(a + 11)), y + R * np.sin(np.radians(a + 11))), 0.12, color="white", width=0.5, fill=ALPHA)
    for a in angles:
        tile(c, np.array([3.4, y]) + R * polar(a), 0.38, a + 90, fill="white")
    line = top + 0.4
    for k in range(6):
        x = 10.05 + 0.95 * (k - 2.5)
        tile(c, (x, line), 0.38, 0, fill="white")
        if k:
            c.circle((x - 0.475, line), 0.12, color="white", width=0.5, fill=BETA)
    heading(c, 3.4, 6.5, r"$\alpha$ links", ALPHA)
    say(c, 3.4, 5.95, "a link stands at the cutting groups")
    heading(c, 10.05, 6.5, r"$\beta$ links", BETA)
    say(c, 10.05, 5.95, "no link comes near them")
    say(c, 3.4, 0.6, "two cutting groups", OTHER)
    say(c, 10.05, 0.6, "a drawing of the idea", GREY)

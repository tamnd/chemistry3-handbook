"""E1, Chapter 14, fig:day-many-rooms. Four families of substances and the rooms where they come back."""

from _e1 import METAL, MINUS, page
from _e1_14 import box, say

from chb.figlib import FULL, figure, tint

ROOMS = ("soap", "shampoo", "teeth", "sun", "coffee", "pans", "baking", "laundry", "limescale", "paint", "lamps", "medicine", "labels", "orange")
ROWS = (("two ends: surfactants", MINUS, (1, 2, 3, 8, 13)), ("the calcium ion", METAL, (1, 2, 3, 5, 7, 8, 9, 10)),
        ("long chains", "#0F6868", (2, 3, 6, 7, 8, 10, 11, 12, 14)), ("acids", "#B45309", (2, 3, 5, 7, 9, 10, 12, 14)))


@figure("e1-14-one-molecule-many-rooms", size=(FULL, 2.25), kind="map",
        alt="A table with fourteen rooms as columns and four families as rows. Surfactants are in the rooms 1, 2, 3, 8 and 13, the calcium ion in 1, 2, 3, 5, 7, 8, 9 and 10, long "
            "chains in 2, 3, 6, 7, 8, 10, 11, 12 and 14, acids in 2, 3, 5, 7, 9, 10, 12 and 14. The column 4, the sun, has question marks.")
def rooms(c):
    page(c, FULL, 2.25)
    x0, dx, y0, dy = 4.4, 0.66, 0.45, 0.72
    box(c, x0 + 2.5 * dx, 0.05, x0 + 3.5 * dx, y0 + 3.5 * dy + 0.1, fill="#F3F4F6", colour="muted", width=0.6)
    for n, name in enumerate(ROOMS):
        x = x0 + n * dx
        c.circle((x, y0 + 3 * dy + 0.85), 0.25, color=None, fill="#1E3A5F")
        say(c, x, y0 + 3 * dy + 0.85, str(n + 1), "white")
        c.text((x - 0.18, y0 + 3 * dy + 1.12), r"\rotatebox{60}{\strut " + name + "}", pos=45, gap=0)
    say(c, 0.15, y0 + 3 * dy + 0.85, "chapter", "muted", "right")
    for r, (name, colour, where) in enumerate(ROWS):
        y = y0 + (3 - r) * dy
        c.segment((x0 - 0.3, y), (x0 + 13 * dx + 0.3, y), color=tint(colour, 0.6), width=0.8)
        say(c, 0.15, y, name, colour, "right")
        for n in where:
            c.circle((x0 + (n - 1) * dx, y), 0.2, color="white", width=0.8, fill=colour)
        c.circle((x0 + 3 * dx, y), 0.24, color=None, fill="#F3F4F6")
        say(c, x0 + 3 * dx, y, "?")

"""S13, Chapter 8, fig:men-metal-or-not. The same blow on a metal and on a crystal of sulfur, drawn with particles."""

import math

from _s13 import page

from chb.figlib import FULL, figure, tint

R = 0.2
TURN = math.radians(14)


def hammer(c, x, y):
    c.path([(x - 0.55, y), (x + 0.55, y), (x + 0.55, y + 0.5), (x - 0.55, y + 0.5)], closed=True, color="ink", width=0.9, fill="#94A3B8")
    c.path([(x + 0.55, y + 0.17), (x + 2.0, y + 0.17), (x + 2.0, y + 0.33), (x + 0.55, y + 0.33)], closed=True, color="ink", width=0.7, fill=tint("#7C2D12", 0.4))
    c.arrow((x - 0.95, y + 0.75), (x - 0.95, y - 0.15), color="ink", width=1.2)


def rows(c, x, y, counts, colour, shift=0.0):
    """Rows of balls that rest in the gaps of the row below; x is the middle."""
    for j, n in enumerate(counts):
        for i in range(n):
            c.circle((x + 2 * R * (i - (n - 1) / 2) + shift * j, y + R + 1.732 * R * j), R, color=colour, width=0.7, fill=tint(colour, 0.5))


@figure("s13-08-metal-or-not", size=(FULL, 2.95), kind="particles",
        alt="Two pieces under a hammer, before and after. The metal is a heap of six rows of balls. After the blow it has three longer rows, "
            "and all balls still touch. The crystal of sulfur is a block of balls. After the blow it is in two pieces with a crack "
            "between them.")
def blow(c):
    page(c, FULL, 2.95)
    n = 0
    for y, name, colour in ((3.7, "metal", "#0D9488"), (0.35, "sulfur", "#A16207")):
        c.text((0.2, y + 1.0), name, pos="right", gap=0, color=colour)
        c.segment((1.9, y), (6.0, y), color="ink", width=1.0)
        c.segment((7.7, y), (13.2, y), color="ink", width=1.0)
        hammer(c, 3.7, y + 2.45)
        c.arrow((6.4, y + 0.9), (7.3, y + 0.9), color="ink", width=1.4)
        n += 1
        if n == 1:
            rows(c, 3.7, y, (7, 6, 7, 6, 7, 6), colour)          # 39 balls
            rows(c, 10.45, y, (13, 14, 12), colour)              # 39 balls again
        else:
            up = 2 * R * 0.93
            for j in range(6):
                k = (4, 4, 3, 3, 4, 3)[j]                         # the crack runs through the block
                for i in range(7):
                    c.circle((3.7 + 2 * R * (i - 3), y + R + up * j), R, color=colour, width=0.7, fill=tint(colour, 0.5))
                    if i < k:                                     # the left piece stands
                        q = (8.75 + 2 * R * i, y + R + up * j)
                    else:                                         # the right piece leans on its outer corner
                        u, v = 2 * R * (i - 6), up * j
                        q = (12.0 + u * math.cos(TURN) + v * math.sin(TURN), y + R - u * math.sin(TURN) + v * math.cos(TURN))
                    c.circle(q, R, color=colour, width=0.7, fill=tint(colour, 0.5))
    c.text((3.7, 7.15), "before the blow")
    c.text((10.45, 7.15), "after the blow")

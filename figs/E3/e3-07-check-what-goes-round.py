"""E3, Chapter 7, fig:oil-check-round. A wheel without names, with the letters A to E."""

import math

from _e3_07 import FAT, FULL, GREY, RAD, bent, figure, math, page, tint, words


@figure("e3-07-check-what-goes-round", size=(FULL, 2.45), aspect="auto", kind="mechanism",
        alt="A wheel with two stations. The station on the left is D and the one on the right is E. A goes in above, B goes in "
            "below on the right, and C comes out below on the left. The names are not given.")
def what_goes_round(c):
    page(c, FULL, 2.45)
    x, y, r = 6.73, 3.15, 1.65
    for a, b in ((155, 25), (-25, -155)):
        c.path([(x + r * 1.5 * math.cos(math.radians(a + (b - a) * k / 40)), y + r * math.sin(math.radians(a + (b - a) * k / 40))) for k in range(41)], color=FAT, width=2.6, arrow="->")
    
    def ball(px, py, t, color):
        c.circle((px, py), 0.34, fill=tint(color, 0.75), color=color, width=1.2)
        words(c, px, py, rf"\textbf{{{t}}}")

    ball(x - 1.5 * r, y, "D", RAD)
    ball(x + 1.5 * r, y, "E", RAD)
    ball(2.6, 5.5, "A", GREY)
    bent(c, (3.0, 5.45), (x - 0.4, y + r + 0.14), 0.12)
    ball(10.9, 0.8, "B", GREY)
    bent(c, (10.5, 0.85), (x + 0.5, y - r - 0.14), 0.12)
    bent(c, (x - 0.5, y - r - 0.14), (3.0, 0.85), 0.12)
    ball(2.6, 0.8, "C", GREY)

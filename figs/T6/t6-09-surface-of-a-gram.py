"""T6, Chapter 9, section 1. The walls inside one gram, laid out flat, beside a person."""

# names
import math

from _t6 import LINE, page, rect, says, tint, words
from _t6_09 import CLAY, WALL

from chb.figlib import FULL, figure
# end

H = 2.75


@figure("t6-09-surface-of-a-gram", size=(FULL, H), kind="drawing",
        alt="A square with a side of 14 metres, seen from the side of a person who stands beside it with 1.7 metres. The square is the wall inside one gram of beads, 200 square metres. An arrow points to a spot that can hardly be seen: the outer surface of the same gram, 15 square centimetres, at the same scale.")
def way(c):
    page(c, FULL, H)
    s = 5.4 / math.sqrt(WALL)
    x0, y0 = 1.0, 0.95
    side = s * math.sqrt(WALL)
    rect(c, x0, y0, x0 + side, y0 + side, colour=CLAY, width=1.4, fill=tint(CLAY, 0.72))
    words(c, x0 + side / 2, y0 + side / 2 + 0.25, ["walls inside", "one gram: 200 m²"])
    c.segment((x0, y0 - 0.25), (x0 + side, y0 - 0.25), width=0.9)
    for x in (x0, x0 + side):
        c.segment((x, y0 - 0.35), (x, y0 - 0.15), width=0.9)
    words(c, x0 + side / 2, y0 - 0.58, "14 m")
    x, h = x0 + side + 1.0, 1.7 * s
    c.circle((x, y0 + 0.9 * h), 0.09 * h, fill=LINE, color=LINE, width=0.5)
    c.path([(x, y0 + 0.8 * h), (x, y0 + 0.42 * h)], color=LINE, width=2.6)
    c.path([(x - 0.13, y0), (x, y0 + 0.44 * h), (x + 0.13, y0)], color=LINE, width=1.8)
    c.path([(x - 0.16, y0 + 0.45 * h), (x, y0 + 0.74 * h), (x + 0.16, y0 + 0.45 * h)], color=LINE, width=1.6)
    words(c, x, y0 - 0.35, "a person", colour="mutedtext")
    q = s * math.sqrt(15e-4)
    px, py = 9.4, 3.9
    rect(c, px - q / 2, py - q / 2, px + q / 2, py + q / 2, colour="#BE123C", width=0.8, fill="#BE123C")
    c.arrow((10.1, 4.6), (px + 0.1, py + 0.1), width=1.4)
    words(c, 10.9, 5.35, ["the outside of", "the same gram:", "15 cm²"])
    says(c, 13.35, 0.35, "computed, one scale for all")

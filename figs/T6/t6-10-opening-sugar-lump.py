"""T6, Chapter 10, opening. One lump of sugar in still water, and one in stirred water."""

# names
import math

from _t6 import B, GREY, LINE, STEEL, TANK, page, says, soft, tint, words
from _t6_10 import solid, water

from chb.figlib import FULL, figure
# end

H = 3.2


@figure("t6-10-opening-sugar-lump", size=(FULL, H), kind="drawing",
        alt="Two glasses of water with the same lump of sugar. In the left glass nobody stirs: heavy streaks of syrup sink from the lump and lie on the bottom. In the right glass a spoon goes round, the lump is smaller, and the syrup is spread through all of the water.")
def way(c):
    page(c, FULL, H)
    for x, name in ((3.45, "still"), (9.95, "stirred")):
        water(c, x - 2.0, 1.45, x + 2.0, 6.1)
        c.path([(x - 2.0, 7.2), (x - 2.0, 1.4), (x + 2.0, 1.4), (x + 2.0, 7.2)], color=STEEL, width=2.6)
        c.segment((x - 2.0, 6.1), (x + 2.0, 6.1), color=TANK, width=1.0)
        words(c, x, 7.55, name)
        c.segment((x - 3.0, 1.33), (x + 3.0, 1.33), color=GREY, width=1.0)
    # the still glass: a hanging lump on a stand of syrup, streaks and a layer
    water(c, 1.5, 1.45, 5.4, 1.95, share=0.35, colour=B)
    water(c, 1.5, 1.95, 5.4, 2.25, share=0.65, colour=B)
    solid(c, 2.85, 1.95, 4.05, 3.15, colour=B, share=0.88)
    for k, s in enumerate((-1, 1)):
        for j in range(3):
            x = 3.45 + s * (0.72 + 0.26 * j)
            c.path(soft([(x - 0.1 * s, 3.0 - 0.25 * j), (x + 0.07 * s, 2.7 - 0.15 * j), (x, 2.45 - 0.08 * j), (x + 0.12 * s, 2.0)]), color=B, width=1.8 - 0.35 * j)
    words(c, 3.45, 5.2, ["clear water"], colour="mutedtext")
    words(c, 6.7, 2.35, ["heavy", "syrup"], colour="mutedtext")
    c.segment((6.15, 2.2), (5.25, 1.8), color=GREY, width=0.8)
    # the stirred glass: a small lump, a spoon and rings
    water(c, 8.0, 1.45, 11.9, 6.05, share=0.84, colour=B)
    solid(c, 9.7, 1.45, 10.35, 2.05, colour=B, share=0.88)
    c.path([(11.45, 7.6), (10.55, 3.3)], color=STEEL, width=4.0)
    c.polygon([(10.75 + 0.28 * math.cos(a), 3.05 + 0.5 * math.sin(a)) for a in [0.2 * math.pi * k for k in range(10)]], fill=tint(STEEL, 0.4), color=STEEL, width=1.4)
    for y in (2.7, 4.3):
        c.path([(9.95 + 1.5 * math.cos(a), y + 0.35 * math.sin(a)) for a in [2.4 + 0.16 * k for k in range(26)]], color=LINE, width=1.2, arrow="->")
    words(c, 6.7, 0.65, "after the same time")
    says(c, 13.35, 0.4, "drawn")

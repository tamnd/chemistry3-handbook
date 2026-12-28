"""T4, Chapter 12, Section 2. Two ways to keep a bed cool, without any sizes."""

from _t4_12 import BACK, ENERGY, FULL, GREY, WATER, arrow, figure, grains, page, says, tint, tower, words

H = 3.0


@figure("t4-12-bed-with-cold-gas", size=(FULL, H), kind="apparatus",
        alt="Two reactors as an idea. Left a tower with four layers of grains. Warm gas goes in at the top, cold gas is let in between the layers, and gas with methanol leaves below. Right a wide vessel with upright tubes full of grains. Gas goes down through the tubes. Water stands around them, bubbles rise in it, and steam leaves at the side near the top.")
def way(c):
    page(c, FULL, H)
    tower(c, 2.7, 1.1, 4.9, 6.2, (0.45, 0.55, 0.65, 0.75), r=0.1)
    arrow(c, [(3.8, 6.95), (3.8, 6.25)], colour=ENERGY, width=1.6)
    words(c, 4.0, 6.75, "warm gas", pos="right", colour=ENERGY)
    arrow(c, [(3.8, 1.05), (3.8, 0.3)], width=1.6)
    words(c, 4.0, 0.55, "gas with methanol", pos="right")
    for y in (4.95, 3.86, 2.67):
        arrow(c, [(1.5, y), (3.6, y)], colour=WATER, width=1.6)
    c.segment((1.5, 2.67), (1.5, 4.95), color=WATER, width=1.6)
    arrow(c, [(0.4, 3.86), (1.5, 3.86)], colour=WATER, width=1.6)
    words(c, 0.1, 4.25, "cold gas", pos="right", colour=WATER)

    x0, x1 = 8.3, 11.6
    c.rounded_rect(x0, 1.1, x1, 6.2, 0.45, color="ink", width=1.5)
    c.path([(x0, 2.0), (x1, 2.0), (x1, 5.3), (x0, 5.3)], closed=True, color="ink", width=1.2, fill=tint(WATER, 0.72), layer=BACK)
    c.segment((x0, 2.0), (x1, 2.0), width=1.4)
    c.segment((x0, 5.3), (x1, 5.3), width=1.4)
    for k in range(4):
        x = 8.72 + 0.82 * k
        c.path([(x - 0.16, 2.0), (x + 0.16, 2.0), (x + 0.16, 5.3), (x - 0.16, 5.3)], closed=True, color="ink", width=1.0, fill="#ffffff")
        grains(c, x - 0.15, 2.02, x + 0.15, 5.28, 0.075)
    for x, y in ((9.13, 2.6), (9.1, 3.5), (9.17, 4.4), (9.95, 3.0), (9.9, 4.0), (9.97, 4.8), (10.78, 2.5), (10.74, 3.6), (10.79, 4.6)):
        c.circle((x, y), 0.08, color=WATER, width=0.8, fill="#ffffff")
    arrow(c, [(9.95, 6.95), (9.95, 6.25)], colour=ENERGY, width=1.6)
    words(c, 10.15, 6.75, "warm gas", pos="right", colour=ENERGY)
    arrow(c, [(9.95, 1.05), (9.95, 0.3)], width=1.6)
    words(c, 10.15, 0.55, "gas with methanol", pos="right")
    arrow(c, [(7.4, 2.4), (8.3, 2.4)], colour=WATER, width=1.6)
    words(c, 7.35, 2.8, "water", colour=WATER)
    arrow(c, [(11.6, 4.9), (12.6, 4.9)], colour=GREY, width=1.6)
    words(c, 12.1, 5.3, "steam", pos="right", colour="mutedtext")

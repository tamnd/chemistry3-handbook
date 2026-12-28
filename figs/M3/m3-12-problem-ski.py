"""M3, Chapter 12, problems. A cut through a ski."""

# names
import random

from _m3 import GREY, METAL, PULL, page, rect, says, soft, words
from _m3_12 import WOOD

from chb.figlib import BACK, FILL, FULL, MAIN, figure, tint
# end

H = 2.7


@figure("m3-12-problem-ski", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A cut through a ski, wide and flat. A thin stiff layer lies on the top and another one below. Between them is a thick core of light wood. A small square edge of steel sits in each lower corner, and a smooth sole lies between the two edges.")
def ski(c):
    page(c, FULL, H)
    x0, x1, y0 = 0.6, 8.6, 1.9
    c.path([(x0 + 0.35, y0 + 0.75), (x1 - 0.35, y0 + 0.75), (x1 - 0.75, y0 + 2.7), (x0 + 0.75, y0 + 2.7)], closed=True, color=WOOD, width=1.2, fill=tint(WOOD, 0.72), layer=BACK)
    dice = random.Random(5)
    for i in range(1, 9):
        u = x0 + 0.75 + (x1 - x0 - 1.5) * i / 8
        if i < 8:
            c.segment((u, y0 + 0.75), (u, y0 + 2.7), color=WOOD, width=1.0)
        for j in range(3):
            v = y0 + 0.95 + 0.62 * j + dice.uniform(-0.08, 0.08)
            c.path(soft([(u - 0.8 + 0.12, v), (u - 0.4, v + 0.18), (u - 0.1, v)]), color=WOOD, width=0.6)
    top = [(x0 + 0.72, y0 + 2.7), (x1 - 0.72, y0 + 2.7), (x1 - 0.8, y0 + 3.05), (x0 + 0.8, y0 + 3.05)]
    c.path(top, closed=True, color=METAL, width=1.1, fill=tint(METAL, 0.35), layer=FILL)
    rect(c, x0 + 0.05, y0 + 0.4, x1 - 0.05, y0 + 0.75, colour=METAL, width=1.1, fill=tint(METAL, 0.35), layer=FILL)
    rect(c, x0 + 0.5, y0, x1 - 0.5, y0 + 0.4, colour=GREY, width=1.0, fill=tint("#111827", 0.55), layer=FILL)
    for a, b in ((x0, x0 + 0.5), (x1 - 0.5, x1)):
        rect(c, a, y0, b, y0 + 0.4, colour=PULL, width=1.2, fill=tint(PULL, 0.4), layer=MAIN)
    for y, u, t in ((y0 + 2.88, x1 - 0.9, "stiff layer"), (y0 + 1.75, x1 - 0.8, "core of light wood"), (y0 + 0.62, x1 - 0.2, "stiff layer"), (y0 + 0.12, x1 - 0.1, "edge of steel")):
        v = {"edge of steel": y0 - 0.25}.get(t, y)
        c.segment((u, y), (9.5, v), color="mutedtext", width=0.9)
        words(c, 9.65, v, t, pos="right")
    words(c, (x0 + x1) / 2, y0 - 0.4, "smooth sole", colour="mutedtext")
    says(c, 13.35, 0.3, "drawn, thicker than it is")

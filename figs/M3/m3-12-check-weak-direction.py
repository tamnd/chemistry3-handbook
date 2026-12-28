"""M3, Chapter 12, section 3. Check: one piece of wood, three loads."""

# names
import random

from _m3 import GREY, arrow, page, rect, says, soft, words
from _m3_12 import WOOD

from chb.figlib import FILL, FULL, figure, tint
# end

H = 2.5


@figure("m3-12-check-weak-direction", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three flat pieces of wood with level lines of grain. A: pulled left and right, along the grain. B: pulled up and down, straight across the grain. C: seen from the side, it lies on two supports and is pressed down in the middle, and the grain runs from one support to the other.")
def three(c):
    page(c, FULL, H)
    dice = random.Random(3)
    for k, t in enumerate("ABC"):
        x, y = 2.4 + 4.3 * k, 3.1
        words(c, x, 5.95, rf"\textbf{{{t}}}")
        w, h = 1.25, 0.95 if k < 2 else 0.25
        rect(c, x - w, y - h, x + w, y + h, colour=WOOD, width=1.2, fill=tint(WOOD, 0.75), layer=FILL)
        n = 9 if k < 2 else 3
        for i in range(n):
            v = y - h + 2 * h * (i + 0.5) / n
            wave = dice.uniform(-0.04, 0.04) if k < 2 else 0
            c.path(soft([(x - w + 0.06, v), (x - 0.4, v + wave), (x + 0.4, v - wave), (x + w - 0.06, v)]), color=WOOD, width=0.8)
        if k == 0:
            arrow(c, x + w, y, x + w + 0.65, y, width=3.0)
            arrow(c, x - w, y, x - w - 0.65, y, width=3.0)
        elif k == 1:
            arrow(c, x, y + h, x, y + h + 0.65, width=3.0)
            arrow(c, x, y - h, x, y - h - 0.65, width=3.0)
        else:
            for s in (-1, 1):
                c.polygon([(x + s * 1.05, y - h), (x + s * 1.05 - 0.25, y - h - 0.5), (x + s * 1.05 + 0.25, y - h - 0.5)], fill=tint(GREY, 0.6), color=GREY, width=1.0)
            arrow(c, x, y + h + 0.95, x, y + h + 0.05, width=3.0)
        words(c, x, 1.0, ("pulled", "pulled", "bent, seen from the side")[k], colour="mutedtext")
    says(c, 13.35, 0.25, "drawn")

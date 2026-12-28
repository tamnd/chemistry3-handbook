"""M3, Chapter 12, section 1. Check: which shade is the matrix?"""

# names
import math
import random

from _m3 import LINE, page, rect, says, words
from _m3_12 import cut, dots, half_round

from chb.figlib import BACK, FILL, FULL, MARK, figure
# end

H = 2.3
PALE, DARK = "#D6DCE4", "#6B7280"


@figure("m3-12-check-who-is-the-matrix", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three square cuts with two shades. Cut 1: separate dark grains with corners in a pale ground. Cut 2: separate pale round threads in a dark ground. Cut 3: pale and dark bands that wind through the whole picture, and both reach from edge to edge.")
def cuts(c):
    page(c, FULL, H)
    s = 3.9
    for k in range(3):
        x0, y0 = 0.4 + 4.4 * k, 0.75
        box = (x0, y0, x0 + s, y0 + s)
        words(c, x0 + s / 2, y0 + s + 0.4, rf"\textbf{{cut {k + 1}}}")
        rect(c, *box, colour=None, width=0, fill=PALE if k != 1 else DARK, layer=BACK)
        if k == 0:
            dice = random.Random(5)
            for x, y in dots(x0 + 0.45, y0 + 0.45, x0 + s - 0.45, y0 + s - 0.45, 0.33, 0.5, 9, gap=0.12):
                x, y = min(max(x, x0 + 0.4), x0 + s - 0.4), min(max(y, y0 + 0.4), y0 + s - 0.4)
                a = dice.uniform(0, 6)
                c.polygon([(x + 0.32 * dice.uniform(0.75, 1.0) * math.cos(a + math.pi * t / 3), y + 0.32 * dice.uniform(0.75, 1.0) * math.sin(a + math.pi * t / 3)) for t in range(6)], fill=DARK, color=DARK, width=0.5, layer=FILL)
        elif k == 1:
            for x, y in dots(*box, 0.27, 0.45, 4, gap=0.07):
                for dx in (-s, 0, s):
                    for dy in (-s, 0, s):
                        if x0 - 0.26 < x + dx < x0 + s + 0.26 and y0 - 0.26 < y + dy < y0 + s + 0.26:
                            c.polygon(half_round(x + dx, y + dy, 0.27, box), fill=PALE, color=PALE, width=0.4, layer=FILL)
        else:
            for j in range(5):
                x = x0 + 0.39 + 0.78 * j
                wave = [0.13 * math.sin(2 * math.pi * t / 15 + 0.9 * j) + 0.08 * math.sin(2 * math.pi * t / 9.5 + 2 * j) for t in range(61)]
                pts = [(x - 0.19 + w, y0 + s * t / 60) for t, w in enumerate(wave)] + [(x + 0.19 + w, y0 + s * t / 60) for t, w in reversed(list(enumerate(wave)))]
                c.polygon(pts, fill=DARK, color=DARK, width=0.4, layer=FILL)
        rect(c, *box, colour=LINE, width=1.2, layer=MARK)
    says(c, 13.3, 0.3, "drawn; two shades, two solids")

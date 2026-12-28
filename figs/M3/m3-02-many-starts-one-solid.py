"""M3, Chapter 2, Section 2.2. Crystals grow from many starts until they touch."""

# names
import math

from _m3 import page, rect, says, words
from _micro import BORDER, SHADES, cells, clip, rows, starts

from chb.figlib import FILL, FULL, figure
# end

H = 1.9


@figure("m3-02-many-starts-one-solid", size=(FULL, H), kind="drawing",
        alt="Four squares in a row. In the first nine small crystals float in a liquid, each with thin lines in its own direction. In the next two they are larger and some touch. In the last one no liquid is left and nine grains with straight borders fill the square.")
def draw(c):
    page(c, FULL, H)
    S = 3.0
    LIQUID = "#FBE3CF"
    turns = (10, 75, 130, 40, 160, 100, 25, 60, 145)
    seeds = starts(9, S, S, seed=11)
    for k, (reach, name) in enumerate(((0.24, "many starts"), (0.52, "they grow"), (0.8, "they touch"), (9, "one solid"))):
        x0, y0 = 0.2 + 3.35 * k, 1.05
        rect(c, x0, y0, x0 + S, y0 + S, width=1.3, fill=LIQUID, layer=FILL)
        for i, p in enumerate(cells(seeds, S, S)):
            if reach < 5:
                for j in range(36):
                    a = math.pi * j / 18
                    p = clip(p, math.cos(a), math.sin(a), reach + seeds[i][0] * math.cos(a) + seeds[i][1] * math.sin(a))
            c.path([(x0 + x, y0 + y) for x, y in p], closed=True, color=BORDER, width=1.0, fill=SHADES[i % 7])
            rows(c, p, x0, y0, turns[i], 0.12)
        words(c, x0 + S / 2, 4.38, name)
    says(c, 13.35, 0.4, "model, all crystals begin at one time and grow equally fast")

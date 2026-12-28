"""M3, Chapter 2, Section 2.4. A filter, a brick, a bone and a foam."""

# names
import math
import random

from _m3 import CERAMIC, LINE, POLYMER, PULL, page, rect, says, soft, words
from _m3_02 import balls, boxed, round_
from _micro import cells, shrink, starts

from chb.figlib import FILL, FULL, LABEL, figure, tint
# end

H = 2.3


@figure("m3-02-pores-by-design", size=(FULL, H), kind="drawing",
        alt="Four squares. A filter of round pieces with open ways between them and blue arrows of water. A brick with single holes in a warm solid. A bone with a dense shell and thin beams inside. A green foam of closed cells with thin walls.")
def draw(c):
    page(c, FULL, H)
    S = 2.95
    for k, (name, job) in enumerate((("filter", "lets water through"), ("brick", "keeps heat"), ("bone", "saves weight"), ("foam", "does both"))):
        x0, y0 = 0.3 + 3.3 * k, 1.75
        def put(poly, fill, colour=LINE, width=0.8):
            poly = boxed(poly, S, S)
            if poly:
                c.path([(x0 + x, y0 + y) for x, y in poly], closed=True, fill=fill, color=colour, width=width, layer=FILL)
        def lump(x, y, r, rng):
            return soft([(x + r * rng.uniform(0.7, 1.15) * math.cos(a * math.pi / 3), y + r * rng.uniform(0.7, 1.15) * math.sin(a * math.pi / 3)) for a in range(6)], closed=True)
        if k == 0:
            for x, y in balls([(-1, -1), (4, -1), (4, 4), (-1, 4)], 7, 0.86, 0.1, 0.1):
                put(round_(x, y, 0.39, 40), tint(CERAMIC, 0.62))
            for x in (0.75, 1.55, 2.35):
                c.path([(x0 + x, y0 + S + 0.45), (x0 + x, y0 + S + 0.05)], arrow="->", color=PULL, width=1.6, layer=LABEL)
                if x != 1.55:
                    c.path([(x0 + x, y0 - 0.02), (x0 + x, y0 - 0.4)], arrow="->", color=PULL, width=1.6, layer=LABEL)
        elif k == 1:
            put([(0, 0), (S, 0), (S, S), (0, S)], tint(CERAMIC, 0.4))
            rng = random.Random(3)
            for x, y in starts(22, S, S, 6, 0.8):
                put(lump(x, y, rng.uniform(0.12, 0.27), rng), "#FFFFFF")
        elif k == 2:
            put([(0, 0), (S, 0), (S, S), (0, S)], "#F3E3C3")
            for p in cells(starts(26, S, S - 0.75, 5), S, S - 0.75):
                q = shrink(p, 0.055)
                if len(q) > 2:
                    put(soft(q, closed=True, times=2), "#FFFFFF")
        else:
            put([(0, 0), (S, 0), (S, S), (0, S)], tint(POLYMER, 0.35))
            for p in cells(starts(34, S, S, 7), S, S):
                q = shrink(p, 0.028)
                if len(q) > 2:
                    put(q, "#FFFFFF", None, 0)
        rect(c, x0, y0, x0 + S, y0 + S, width=1.2)
        words(c, x0 + S / 2, 1.2, name)
        words(c, x0 + S / 2, 0.8, job, colour="mutedtext")
    says(c, 13.35, 0.3, "drawn, not to one scale")

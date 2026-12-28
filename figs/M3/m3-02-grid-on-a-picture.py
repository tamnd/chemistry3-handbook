"""M3, Chapter 2, Section 2.6. A hundred points on a pattern with two phases."""

# names
import random

from _m3 import LINE, page, says, words
from _micro import area, at, cells, grains, starts

from chb.figlib import FULL, LABEL, figure
# end

H = 3.05


@figure("m3-02-grid-on-a-picture", size=(FULL, H), kind="drawing",
        alt="A square pattern of grey and orange patches with ten rows of ten points. The points on orange have a ring. Beside each row stands the number of its rings, and the sum of the ten numbers is 28.")
def draw(c):
    page(c, FULL, H)
    S = 6.6
    seeds = starts(45, 10, 10, 1192)
    polys = cells(seeds, 10, 10)
    order, rng, dark, full = list(range(45)), random.Random(1192), set(), 0
    rng.shuffle(order)
    for i in order:
        if full + area(polys[i]) < 28.6:
            dark.add(i)
            full += area(polys[i])
    x0, y0 = 1.6, 0.6
    grains(c, polys, x0, y0, S / 10, fill=lambda i: "#F5B971" if i in dark else "#D7DBE0", width=1.0)
    total = 0
    for j in range(10):
        hits = 0
        for i in range(10):
            x, y = i + 0.5, j + 0.5
            p = (x0 + S / 10 * x, y0 + S / 10 * y)
            c.circle(p, 0.045, fill="ink", color="ink", layer=LABEL)
            if at(seeds, x, y) in dark:
                c.circle(p, 0.14, color="#7C2D12", width=1.3, layer=LABEL)
                hits += 1
        total += hits
        words(c, x0 + S + 0.5, y0 + S / 10 * (j + 0.5), str(hits))
    if total != 28:
        raise ValueError(f"{total} hits")
    c.segment((x0 + S + 0.2, y0 - 0.02), (x0 + S + 0.8, y0 - 0.02), color=LINE, width=0.9)
    words(c, x0 + S + 0.5, y0 - 0.28, "28")
    words(c, 11.1, 4.4, ["100 points", "28 hits", "share about 28 percent"], line=0.55)
    words(c, x0 + S + 0.5, y0 + S + 0.27, "hits", colour="mutedtext")
    says(c, 13.35, 0.32, "counted by a program")

"""M3, Chapter 9, fig:lum-ceramic. Two plates of one oxide, with and without pores."""

import numpy as np
from _m3_09 import BACK, FILL, grains, page, ray, rect, words

from chb.figlib import FULL, figure

H = 2.7
COLOURS = "real"


@figure("m3-09-ceramic-without-pores", size=(FULL, H), kind="drawing",
        alt="Two plates made of the same grains. The left plate has many small round pores at the borders of the grains: a ray from above goes to and fro between them and comes out again at the top, and "
            "the plate looks white. The right plate has no pores: three rays go straight through all grains, and the plate is clear.")
def ceramic(c):
    page(c, FULL, H)
    g = np.random.default_rng(3)
    for x0, fill, edge, pale in ((0.7, "#F1EDE6", "#B9A98C", 0.0), (7.36, "#E7EFF1", "#A9BCC2", 0.0)):
        cells = grains(x0, 2.0, x0 + 5.4, 4.7, 0.78, 6)
        for cell in cells:
            c.polygon(cell, color=edge, width=0.6, fill=fill, layer=BACK)
        if x0 < 1:
            for cell in cells:
                for k, (x, y) in enumerate(cell):
                    if x0 + 0.12 < x < x0 + 5.28 and 2.12 < y < 4.58 and g.uniform() < 0.42:
                        c.circle((x, y), 0.075 + 0.03 * g.uniform(), color="#57534E", width=0.7, fill="#FFFFFF", layer=FILL)
        rect(c, x0, 2.0, x0 + 5.4, 4.7, colour="#6B7280", width=1.2)
    ray(c, [(2.3, 6.1), (2.4, 4.05), (2.05, 3.55), (2.75, 3.25), (2.5, 2.75), (3.35, 2.95), (3.05, 3.65), (3.6, 4.0), (3.35, 4.45), (3.75, 6.1)], width=2.0)
    ray(c, [(4.75, 6.1), (4.7, 4.15), (5.2, 3.85), (4.6, 3.3), (5.3, 3.1), (5.6, 3.8), (5.45, 4.3), (5.75, 5.6)], width=2.0)
    for x in (8.6, 10.06, 11.52):
        ray(c, [(x, 6.1), (x, 0.95)], width=2.0)
    words(c, 3.4, 6.45, "with pores: white")
    words(c, 10.06, 6.45, "without pores: clear")
    words(c, 3.4, 1.45, "the light finds no way down")
    words(c, 3.4, 0.55, "same grains, same oxide", colour="mutedtext")
    words(c, 10.06, 0.55, "same grains, same oxide", colour="mutedtext")

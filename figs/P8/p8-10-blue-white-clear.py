"""P8, Chapter 10, fig:stl-blue-white-clear. Bluish, white and clear."""

import random

from _p8_10 import BACK, BLUE, OIL, ORANGE, arrow, crowd, grains, page, tint, words

from chb.figlib import figure


@figure("p8-10-blue-white-clear", size=(5.3, 2.9), kind="drawing",
     alt="Three glasses. The first is pale blue and has tiny balls in it: thin milk without fat, one turn of the light. The second is white with large drops: whole milk, many turns. The third looks clear, and dashed circles show where the glass balls are.")
def blue_white_clear(c):
    page(c, 5.3, 2.9)
    rng = random.Random(15)
    for i, (n, m, col) in enumerate(((["thin milk", "without fat"], "bluish", tint("#60A5FA", 0.6)), ("whole milk", "white", "white"), (["glass balls in a", "liquid of one index"], "clear", None))):
        x0 = 0.8 + 4.25 * i
        if col:
            c.polygon([(x0, 1.7), (x0 + 3.2, 1.7), (x0 + 3.2, 5.0), (x0, 5.0)], fill=col, color=None, width=0, layer=BACK)
        c.path([(x0, 5.5), (x0, 1.7), (x0 + 3.2, 1.7), (x0 + 3.2, 5.5)], color="ink", width=1.5)
        c.segment((x0, 5.0), (x0 + 3.2, 5.0), color="muted", width=0.9)
        words(c, x0 + 1.6, 6.1, m)
        words(c, x0 + 1.6, 0.95, n)
        if i == 0:
            grains(c, crowd(rng, 45, x0 + 0.15, x0 + 3.05, 1.85, 4.85, apart=0.28), 0.04)
            c.path([(x0 - 0.5, 3.3), (x0 + 1.7, 3.3)], color=ORANGE, width=1.5, arrow="->")
            c.path([(x0 + 1.75, 3.35), (x0 + 2.3, 4.7)], color=BLUE, width=1.5, arrow="->")
        if i == 1:
            for x, y in crowd(rng, 28, x0 + 0.3, x0 + 2.95, 1.98, 4.72, apart=0.46):
                c.circle((x, y), 0.2, fill=tint(OIL, 0.82), color=tint(OIL, 0.45), width=0.7)
            way_ = [(x0 - 0.5, 3.3), (x0 + 0.7, 3.4), (x0 + 1.3, 4.3), (x0 + 1.9, 3.2), (x0 + 1.1, 2.6), (x0 + 1.6, 2.1), (x0 + 2.5, 2.7), (x0 + 2.2, 3.9), (x0 + 2.8, 4.75)]
            c.path(way_, color=ORANGE, width=1.5, arrow="->")
        if i == 2:
            for x, y in crowd(rng, 12, x0 + 0.4, x0 + 2.8, 2.05, 4.65, apart=0.62):
                c.circle((x, y), 0.27, color="muted", width=0.7, dash="dashed")
            c.path([(x0 - 0.5, 3.3), (x0 + 3.75, 3.3)], color=ORANGE, width=1.5, arrow="->")

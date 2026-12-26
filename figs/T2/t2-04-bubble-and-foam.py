"""T2, Chapter 4, fig:mfx-bubble-and-foam. One litre of gas as one bubble, as bubbles of 2 cm and as bubbles of 2 mm, with the whole surface."""

from _t2 import BACK, FILL, GREY, WATER, page, words
from _t2_04 import math, random, rect

from chb.figlib import FULL, figure

one = (6 * 1e-3 / math.pi) ** (1 / 3)
assert round(math.pi * one**2, 2) == 0.05 and round(6e-3 / 0.02, 3) == 0.3 and round(6e-3 / 0.002, 2) == 3


@figure("t2-04-bubble-and-foam", size=(FULL, 2.8), kind="drawing",
        alt="Three boxes. One large bubble has 0.05 square metres. Bubbles of 2 centimetres have 0.3 square metres. Tiny bubbles of "
            "2 millimetres have 3 square metres.")
def views(c):
    page(c, FULL, 2.8)
    def bubble(x, y, r):
        c.circle((x, y), r, color=GREY, width=0.9 if r > 0.1 else 0.5, fill="#FFFFFF", layer=FILL)


    for k, (name, area) in enumerate((("one bubble of 12 cm", "0.05 m²"), ("bubbles of 2 cm", "0.3 m²"), ("bubbles of 2 mm", "3 m²"))):
        x = 0.4 + 4.35 * k
        rect(c, x, 1.7, x + 3.95, 6.0, colour=WATER, fill=WATER, k=0.75, width=0.9, layer=BACK)
        words(c, x + 1.97, 6.5, name)
        words(c, x + 1.97, 1.15, area)
    bubble(2.37, 3.85, 1.65)
    rng = random.Random(5)
    for x0, r, n, gap in ((4.75, 0.28, 24, 0.62), (9.1, 0.04, 420, 0.1)):
        seen = []
        while len(seen) < n:
            p = (rng.uniform(x0 + r + 0.08, x0 + 3.87 - r), rng.uniform(1.78 + r, 5.92 - r))
            if all(math.dist(p, q) >= gap for q in seen):
                seen.append(p)
                bubble(*p, r)
    words(c, 6.7, 0.5, "each time 1 litre of gas; not all bubbles are drawn", colour="mutedtext")

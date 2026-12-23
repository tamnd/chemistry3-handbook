"""E1, Chapter 9, fig:scl-pair-in-drain. The first product waits in the bend, and a card at the tap says so."""

from _e1 import page
from _e1_09 import BAD, GOOD
from _e1_09b import basin, bend, frame, full, hairs, pipe

from chb.figlib import FILL, FULL, figure, tint


@figure("e1-09-same-pair-in-the-drain", size=(FULL, 2.2), kind="drawing",
        alt="Three frames of one drain. First a product stands in the pipe and has not opened it. Then the next day it still stands in the bend, though the basin "
            "looks empty. Last, a card at the basin says what is in the drain and since when, and no second product comes.")
def drain(c):
    page(c, FULL, 2.2)
    w, g = 4.3, 0.25
    for k, t in enumerate(("the first did not help", "the next day it is still there", "a card for the plumber")):
        x0 = 0.05 + k * (w + g)
        frame(c, x0, 0.1, w, 4.8, t, k + 1)
        x, y = x0 + 1.45, 2.75
        pts, low = bend(x, y, 0.6, 1.2, 0.9)
        wet = full(pts, low, x, 0.6, 0.2)
        pipe(c, pts, 0.55, wet)
        basin(c, x, y, 2.4, 0.8, 0.55)
        c.path([(x, y - 0.05), *wet[1:]] if k == 0 else wet, color=tint(BAD, 0.6), width=28.35 * 0.43, layer=FILL)
        hairs(c, (x, low + 0.35), 0.42, 6, 0.5)
        if k == 1:
            c.text((x + 0.3, y + 1.55), "it looks empty", color="mutedtext")
        if k == 2:
            c.rounded_rect(x0 + 0.35, 3.75, x0 + 3.95, 4.75, 0.08, color=GOOD, width=1.2, fill="white", layer=FILL)
            for j, words in enumerate(("In this drain: name of", "the product, day, hour")):
                c.text((x0 + 0.5, 4.5 - 0.45 * j), words, pos="right", gap=0)

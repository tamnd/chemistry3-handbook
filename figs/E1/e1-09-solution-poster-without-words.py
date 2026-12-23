"""E1, Chapter 9, fig:scl-solution-poster. Solution: the rule of the chapter in four pictures without a word."""

from _e1 import WATER, page
from _e1_09 import BAD, IRON, cross, hook
from _e1_09b import bottle

from chb.figlib import FILL, FULL, MAIN, figure, tint


def bucket(c, x, y):
    c.path([(x, y + 1.0), (x + 0.2, y), (x + 1.2, y), (x + 1.4, y + 1.0)], color=IRON, width=1.6)


@figure("e1-09-solution-poster-without-words", size=(FULL, 2.0), kind="drawing",
        alt="Four pictures without words. One closed bottle beside a bucket, with a green hook. Two closed bottles beside a bucket, with a red cross. A closed bottle, "
            "then a tap with running water, then another closed bottle, with a green hook. An arrow from a closed bottle to a drinking glass with a grey liquid, with a red cross.")
def poster(c):
    page(c, FULL, 2.0)
    x = 0.05
    for w, good in ((2.45, True), (3.15, False), (4.2, True), (2.9, False)):
        c.rounded_rect(x, 0.1, x + w, 4.95, 0.15, color="muted", width=0.9)
        (hook if good else cross)(c, (x + w / 2, 4.35), 0.32, width=3.2)
        x += w + 0.2
    for x, colour in ((0.17, IRON), (2.82, IRON), (5.03, BAD), (6.2, IRON), (9.35, BAD), (10.55, IRON)):
        bottle(c, x, 0.9, 0.75, 2.2, colour, lock=True)
    bucket(c, 1.0, 0.9)
    bucket(c, 3.6, 0.9)
    c.path([(7.4, 3.3), (8.15, 3.3), (8.15, 2.95)], color=IRON, width=4)
    c.segment((8.15, 2.85), (8.15, 1.0), color=WATER, width=5)
    c.arrow((7.1, 1.9), (7.85, 1.9), width=1.4)
    c.arrow((8.45, 1.9), (9.2, 1.9), width=1.4)
    c.arrow((11.4, 1.7), (11.95, 1.7), width=1.4)
    c.path([(12.0, 2.6), (12.17, 0.9), (13.0, 0.9), (13.17, 2.6)], color=IRON, width=1.6, layer=MAIN)
    c.path([(12.17, 0.95), (13.0, 0.95), (13.09, 1.9), (12.08, 1.9)], closed=True, color=None, fill=tint(IRON, 0.6), layer=FILL)

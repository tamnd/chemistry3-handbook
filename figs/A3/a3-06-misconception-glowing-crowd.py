"""A3, Chapter 6, fig:flm-crowd. The wrong picture, where all atoms glow, and a field of 10,000 squares with two bright ones."""

from _a3 import ANALYTE, cross, hook, page, tint
from _a3_06 import GLOW, atom, share, words

from chb.figlib import FULL, figure

H = 2.9
BRIGHT = ((23, 71), (68, 34))
assert round(10000 * share(589.2935, 2500)) == len(BRIGHT)


@figure("a3-06-misconception-glowing-crowd", size=(FULL, H), kind="drawing",
        alt="On the left a field in which all sixteen atoms shine, with a cross. On the right a square of one hundred by one hundred small cells with a hook. Only two of its cells are bright, and each has a ring round it.")
def crowd(c):
    page(c, FULL, H)
    c.polygon([(0.9, 1.3), (5.7, 1.3), (5.7, 6.1), (0.9, 6.1)], fill=tint(GLOW, 0.9), color="muted", width=0.8)
    for i in range(4):
        for j in range(4):
            atom(c, 1.6 + 1.13 * i, 2.0 + 1.13 * j, 0.14, GLOW, bright=True)
    x0, s = 7.9, 0.048
    c.polygon([(x0, 1.3), (x0 + 100 * s, 1.3), (x0 + 100 * s, 1.3 + 100 * s), (x0, 1.3 + 100 * s)], fill=tint(ANALYTE, 0.55), color=ANALYTE, width=0.6)
    for k in range(1, 100):
        c.segment((x0 + k * s, 1.3), (x0 + k * s, 1.3 + 100 * s), color="white", width=0.25)
        c.segment((x0, 1.3 + k * s), (x0 + 100 * s, 1.3 + k * s), color="white", width=0.25)
    for i, j in BRIGHT:
        x, y = x0 + i * s, 1.3 + j * s
        c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=GLOW, color=GLOW, width=0.8)
        c.circle((x + s / 2, y + s / 2), 0.2, n=32, fill=None, color=GLOW, width=1.4)
    cross(c, 1.0, 0.75)
    words(c, 1.35, 0.75, "all atoms glow", pos="right")
    hook(c, 7.95, 0.75)
    words(c, 8.35, 0.75, "two of 10,000 glow", pos="right")

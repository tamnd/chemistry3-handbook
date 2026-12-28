"""E3, Chapter 7, fig:oil-error-mould. The wrong picture of small beings in the oil, and oxygen at the chains."""

import math

from _e3_07 import FAT, FAT_LIGHT, FULL, GUARD, WRONG, chain, cross, figure, hook, math, oil, oxygen, page, panel, tint, words


@figure("e3-07-error-rancid-is-mould", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Left, a drop of oil with small round beings in it, crossed out. Right, the same drop with chains, and molecules of "
            "oxygen at the double bonds, with a hook.")
def mould(c):
    page(c, FULL, 2.3)
    for x, color in ((3.4, WRONG), (10.05, GUARD)):
        panel(c, x - 3.1, 0.25, x + 3.1, 5.6, color)
        c.circle((x, 3.05), 1.75, fill=tint(FAT_LIGHT, 0.45), color=FAT, width=1.2)
    for px, py, a in ((-0.8, 0.6, 0), (0.5, 0.9, 40), (0.9, -0.2, 90), (-0.3, -0.6, 20), (-1.0, -0.5, 130), (0.3, 0.1, -30)):
        x, y = 3.4 + px, 3.05 + py
        c.circle((x, y), 0.22, fill=tint(GUARD, 0.6), color=GUARD, width=1.0)
        for s in (-1, 1):
            t = math.radians(a + 25 * s)
            c.segment((x + 0.22 * math.cos(t), y + 0.22 * math.sin(t)), (x + 0.38 * math.cos(t), y + 0.38 * math.sin(t)), color=GUARD, width=0.9)
    cross(c, 6.0, 5.05, 0.25)
    words(c, 3.4, 0.7, "“something eats the oil”")
    for px, py in ((-1.2, 0.75), (-1.35, -0.15), (-1.0, -1.05)):
        chain(c, 10.05 + px, 3.05 + py, n=9, step=0.27)
    for px, py, a in ((0.2, 1.25, 20), (0.55, 0.35, -20), (-0.4, 0.35, 70), (0.1, -0.55, 10)):
        oxygen(c, 10.05 + px, 3.05 + py, 0.13, a)
    hook(c, 12.65, 5.05, 0.27)
    words(c, 10.05, 0.7, "oxygen at the weak places")

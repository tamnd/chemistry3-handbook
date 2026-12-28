"""T6, Chapter 1, section 6. What you know about a reaction, and which vessel it asks for."""

import math

from _t6 import GREY, LINE, REAL, TANK, TUBE, page, panel, words
from _t6_01 import FULL, figure
from _vessels import batch, tank, tube

H = 3.9


@figure("t6-01-map-of-choice", size=(FULL, H), kind="drawing",
        alt="A table with five rows. The rate falls all the way: a tube. The rate does not care: either one. The rate rises first and then falls: a tank and then a tube. Small amounts of many products: a batch. Much heat, or a solid that must be kept moving: a tank, or see Chapters 3 and 4.")
def way(c):
    page(c, FULL, H)
    rows = (("The rate falls all the way", "a tube, or a batch", lambda x: 0.2 / (1 - 0.8 * x), "tube"),
            ("The rate stays the same", "the one that is cheaper", lambda x: 0.45, "both"),
            ("It rises first, then falls", "a tank, then a tube", lambda x: 0.25 + 2.6 * (x - 0.5) ** 2, "two"),
            ("Ten products, a little of each", "a batch", None, "batch"),
            ("Much heat, or thick mud", "a tank, more in Chapter 4", None, "tank"))
    words(c, 3.2, 9.5, "what you know", colour="mutedtext")
    words(c, 11.6, 9.5, "what to try first", colour="mutedtext")
    for k, (know, pick, f, kind) in enumerate(rows):
        y = 7.45 - 1.83 * k
        panel(c, 0.1, y, 13.35, y + 1.73, None, GREY)
        words(c, 0.4, y + 0.86, know, pos="right")
        if f:
            c.path([(5.5, y + 1.5), (5.5, y + 0.25), (7.0, y + 0.25)], color=LINE, width=0.9)
            c.path([(5.5 + 1.4 * i / 30, y + 0.25 + 1.2 * f(i / 30)) for i in range(31)], color=REAL, width=2.0)
        if kind in ("tube", "both"):
            tube(c, 7.9 if kind == "tube" else 8.6, y + 0.86, length=1.0 if kind == "tube" else 0.75, h=0.4, reach=0.15, left=lambda s: math.exp(-2 * s))
        if kind in ("both", "two", "tank"):
            tank(c, {"both": 7.7, "two": 7.75, "tank": 8.3}[kind], y + 0.2, w=0.8, h=0.9, reach=0.25, stir=False, arrows=False, left=0.35)
        if kind == "two":
            tube(c, 8.75, y + 0.5, length=0.75, h=0.35, reach=0.12, left=lambda s: 0.35 - 0.3 * s)
        if kind == "batch":
            batch(c, 8.3, y + 0.25, w=0.85, h=1.0, stir=False)
        words(c, 9.75, y + 0.86, pick, pos="right", colour={"tube": TUBE, "tank": TANK}.get(kind, "ink"))

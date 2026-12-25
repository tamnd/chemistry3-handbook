"""M1, Chapter 1, fig:btl-check-which-one-sinks. Three unknown pieces in two liquids."""

from _m1_01 import BRINE, GREY, SALT, TAP, WATER, bowl, floats, page, slab, words

from chb.figlib import FULL, figure

W = FULL * 0.95
UP = {"X": (True, True), "Y": (False, True), "Z": (False, False)}
DEEP = {"X": 0.93, "Y": 1.07}             # only for how deep a piece floats; the figure does not name a plastic


@figure("m1-01-check-which-one-sinks", size=(W, 1.85), kind="apparatus",
        alt="Two bowls. In tap water piece X floats, and Y and Z lie on the bottom. In salt water X and Y float, and Z lies on the bottom.")
def which(c):
    page(c, W, 1.85)
    for k, (x, liquid, colour, t) in enumerate(((3.2, TAP, WATER, "tap water"), (9.6, SALT, BRINE, "salt water"))):
        top, _ = bowl(c, x, 0.9, 5.9, 2.9, colour, full=0.72)
        for j, (name, up) in enumerate(UP.items()):
            y = floats(top, DEEP[name], liquid, 0.5) if up[k] else 0.9 + 0.28
            slab(c, x + 1.35 * (j - 1), y, 0.95, 0.5, GREY, letter=name, k=0.65)
        words(c, x, 0.45, t, colour)

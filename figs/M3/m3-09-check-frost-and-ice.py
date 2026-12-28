"""M3, Chapter 9, fig:lum-check-frost. Three layers of ice on a dark plate."""

from _m3_09 import BACK, FILL, grains, page, rect, shrink, words

from chb.figlib import FULL, figure

H = 1.95
COLOURS = "real"


@figure("m3-09-check-frost-and-ice", size=(FULL, H), kind="drawing",
        alt="Three layers on three dark plates. a: a smooth sheet of ice. b: the same ice as small grains with air between them. c: the same grains with water between them.")
def frost(c):
    page(c, FULL, H)
    for i, (name, word) in enumerate((("a", "one sheet of ice"), ("b", "grains with air"), ("c", "grains with water"))):
        x0 = 0.6 + 4.3 * i
        x1 = x0 + 3.65
        rect(c, x0, 1.0, x1, 1.75, colour="#111827", fill="#374151", width=1.0, layer=BACK)
        if name == "a":
            rect(c, x0, 1.75, x1, 3.6, colour="#6FA8C7", fill="#D9ECF5", width=1.0, layer=FILL)
        else:
            if name == "c":
                rect(c, x0, 1.75, x1, 3.6, colour="#3B82A6", fill="#9CCBE3", width=1.0, layer=BACK)
            for cell in grains(x0 + 0.03, 1.78, x1 - 0.03, 3.6, 0.5, 5):
                c.polygon(shrink(cell, 0.16), color="#6FA8C7", width=0.7, fill="#E8F4FA", layer=FILL)
        words(c, x0 + 0.1, 4.35, rf"\textit{{{name}}}", pos="right", gap=0)
        words(c, (x0 + x1) / 2, 0.45, word)

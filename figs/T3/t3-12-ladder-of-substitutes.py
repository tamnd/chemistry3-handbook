"""T3, Chapter 12, fig:gwr-ladder-of-substitutes. Four rungs away from a substance, for the slip from the till. The examples are ours."""

from _t3 import FILL, GREY, MASS, page, tint, words

from chb.figlib import FULL, figure


@figure("t3-12-ladder-of-substitutes", size=(FULL, 2.8), kind="drawing",
        alt="A stair with four steps that rises to the right. Step 1: a cousin, bisphenol S in place of A. Step 2: another family, "
            "a coating of another kind. Step 3: another way, a printer with a pigment. Step 4: no job, no slip at all.")
def views(c):
    page(c, FULL, 2.8)
    for k, (name, lines) in enumerate((("a cousin", ["bisphenol S in", "place of A"]), ("another family", ["a coating of", "another kind"]), ("another way", ["a printer with", "a pigment"]), ("no job", ["no slip at all"]))):
        x, top = 0.3 + 3.22 * k, 3.0 + 1.05 * k
        c.polygon([(x, 0.9), (x + 3.22, 0.9), (x + 3.22, top), (x, top)], fill=tint(MASS, 0.92 - 0.1 * k), color=MASS, width=1.2, layer=FILL)
        words(c, x + 1.61, top - 0.42, f"{k + 1}: {name}", colour="ink")
        words(c, x + 1.61, top - 1.35, lines, colour="mutedtext")
    words(c, 0.35, 0.45, "near to the old substance", pos="right", colour="mutedtext")
    words(c, 13.1, 0.45, "far from it", pos="left", colour="mutedtext")
    c.arrow((4.9, 0.45), (11.0, 0.45), color=GREY, width=1)

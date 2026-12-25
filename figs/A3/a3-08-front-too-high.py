"""A3, Chapter 8, fig:ppr-late. Two marks for the front, 60 and 63 mm."""

from _a3_08 import FIRST, GREY, PENCIL, RIGHT, SECOND, WATER, WRONG, measure, page, strip, words

from chb.figlib import FULL, figure

H = 3.3


@figure("a3-08-front-too-high", size=(FULL, H), kind="drawing",
        alt="One strip twice. Left, the front is marked at 60 mm at once, and the spot at 24 mm gives 0.400. Right, the water has crept on, the dashed mark stands "
            "at 63 mm, and the same spot gives 0.381.")
def late(c):
    page(c, FULL, H)
    for x, top, title, value in ((3.0, 60, "marked at once", "0.400"), (9.4, 63, "marked too late", "0.381")):
        at = strip(c, x, 1.35, 1.7, 0.09, wet=top, spots=((24, FIRST), (48, SECOND)), low=-8, high=70)
        c.segment((x - 0.85, at(60)), (x + 0.85, at(60)), color=PENCIL if top == 60 else GREY, width=1.3 if top == 60 else 0.5)
        if top == 63:
            c.segment((x - 0.85, at(63)), (x + 1.2, at(63)), color=WRONG, width=1.4, dash="dashed")
        measure(c, x + 1.15, at(0), at(24), "24 mm", FIRST)
        measure(c, x - 1.15, at(0), at(top), f"{top} mm", PENCIL if top == 60 else WRONG, side=-1)
        words(c, x, 8.1, title, RIGHT if top == 60 else WRONG)
        words(c, x + 1.3, at(40), r"$R_\mathrm{f} = " + value + "$", pos="right")
    c.arrow((8.0 + 2.9, 1.35 + 0.09 * 57), (8.0 + 2.9, 1.35 + 0.09 * 63), color=WATER, width=1.2)
    words(c, 11.1, 1.35 + 0.09 * 66, "it crept on", WATER, "right")

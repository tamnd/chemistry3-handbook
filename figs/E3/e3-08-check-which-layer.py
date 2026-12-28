"""E3, Chapter 8. Check question: three layers."""

from _e3_08 import BRIGHT, BROWN, FULL, GREY, INK, PURPLE, field, figure, page, words


@figure("e3-08-check-which-layer", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A cut through a piece of meat with three layers. The upper one, A, is bright red, the thin one below it, B, is "
             "brown, and the thick lower one, C, is purple. Air is above.")
def check_which_layer(c):
    page(c, FULL, 1.75)
    for y0, y1, color, name in ((0.35, 2.35, PURPLE, "C"), (2.35, 2.75, BROWN, "B"), (2.75, 3.6, BRIGHT, "A")):
        field(c, 3.6, y0, 9.4, y1, fill=color, color=None)
        y = (y0 + y1) / 2
        c.segment((9.45, y), (10.1, y), color=GREY, width=0.8)
        words(c, 10.2, y, name, pos="right")
    field(c, 3.6, 0.35, 9.4, 3.6, color=INK, width=0.9)
    words(c, 6.5, 4.0, "air", color="mutedtext")

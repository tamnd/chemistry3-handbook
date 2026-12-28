"""O3, Chapter 14: opening two drawings."""

from _o3_14_draw import FULL, page, A, B, frame, ion, lines, words, figure


@figure("o3-14-opening-two-drawings", size=(FULL, 3.35), aspect="auto", kind="structure",
        alt="Above, in a frame with a solid line, two forms of a cage of seven carbon atoms with a plus sign, and the sign of "
            "a balance between them. Below, in a frame with a dashed line, one form of the same cage with dotted lines.")
def opening_two_drawings(c):
    page(c, FULL, 3.35)
    frame(c, 0.1, 4.45, 13.3, 8.4, A, 0.96, 1.1)
    frame(c, 0.1, 0.1, 13.3, 4.05, B, 0.96, 1.1, dash="dashed")
    for x, kind in ((4.4, "left"), (10.2, "right")):
        ion(c, kind, (x, 6.45), 0.98, names=" " * 7)
    words(c, 7.3, 6.45, "⇌")
    lines(c, 0.4, 7.75, ["two forms that change", "into each other"], A, "right")
    ion(c, "bridge", (7.3, 2.05), 0.98, names=" " * 7)
    lines(c, 0.4, 3.4, ["one form", "with dotted lines"], B, "right")
    words(c, 11.4, 2.05, r"$\mathrm{C_7H_{11}^{+}}$")

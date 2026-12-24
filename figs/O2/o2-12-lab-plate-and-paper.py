"""O2, Chapter 12, fig:amn-lab-plates. Two plates with fish, a slip of paper under each."""

from _o2_12 import FILL, LEMON, WATER, drop_of, fish, page, plate, slice_of, tint, words

from chb.figlib import FULL, figure

H = 2.15


@figure("o2-12-lab-plate-and-paper", size=(FULL, H), aspect="auto", kind="apparatus",
        alt="Two equal plates on a table, each with a piece of fish. A drop of lemon juice falls on the left one and a drop of water on the right one. Under each plate lies a slip of paper, drawn with a dashed "
            "edge because it cannot be seen: L on the left and W on the right.")
def plates(c):
    page(c, FULL, H)
    c.polygon([(0.1, 0.35), (13.36, 0.35), (12.5, 2.6), (0.96, 2.6)], color="muted", width=0.8, fill=tint("#92400E", 0.9), layer=FILL)
    for x, letter, colour, say in ((3.75, "L", LEMON, "lemon juice"), (9.7, "W", WATER, "water")):
        plate(c, x, 1.75, 2.2, 0.5)
        fish(c, x - 0.1, 1.85, 0.95)
        c.polygon([(x - 0.42, 0.55), (x + 0.42, 0.55), (x + 0.36, 1.1), (x - 0.36, 1.1)], color=colour, width=1.0, fill="white", dash="dashed")
        words(c, x, 0.82, letter, colour)
        drop_of(c, x, 3.25, 0.24, colour)
        words(c, x + 0.6, 3.3, say, colour, pos="right")
        c.path([(x, 2.9), (x, 2.4)], color=colour, width=1.0, arrow="->")
    slice_of(c, 2.6, 4.5, 0.5)
    c.path([(10.35, 5.05), (10.2, 4.1), (9.2, 4.1), (9.05, 5.05)], color="muted", width=1.2)
    c.polygon([(10.27, 4.55), (10.2, 4.1), (9.2, 4.1), (9.13, 4.55)], color=None, fill=tint(WATER, 0.6))
    c.path([(3.3, 5.05), (3.45, 4.1), (4.45, 4.1), (4.6, 5.05)], color="muted", width=1.2)
    c.polygon([(3.38, 4.55), (3.45, 4.1), (4.45, 4.1), (4.52, 4.55)], color=None, fill=tint(LEMON, 0.5))

"""M1, Chapter 10: order of the blocks."""

from _m1_10 import arrow, cross, hook, page, sheet, words

from chb.figlib import FULL, figure


H = 1.75


@figure("m1-10-order-of-the-blocks", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A table with three rows for the living ends and three columns for the monomers, both in the order styrene, methacrylate, cyanoacrylate. The end of styrene starts all three. The end "
            "of methacrylate starts methacrylate and cyanoacrylate. The end of cyanoacrylate starts only cyanoacrylate.")
def order(c):
    page(c, FULL, H)
    names = ("styrene", "methacrylate", "cyanoacrylate")
    wide = (3.6, 2.6, 2.6, 2.6)
    ys = sheet(c, 1.6, 4.0, wide, [("the end of", *names), *((n, "", "", "") for n in names)], high=0.85)
    for r, y in enumerate(ys[1:]):
        for k in range(3):
            x = 1.6 + 3.6 + 2.6 * (k + 0.5)
            (hook if k >= r else cross)(c, x, y)
    words(c, 0.75, ys[1], "restless", "mutedtext")
    words(c, 0.75, ys[3], "calm", "mutedtext")
    arrow(c, (0.75, ys[1] - 0.35), (0.75, ys[3] + 0.35), "muted")

"""P6, Chapter 3, fig:prt-error. The sum does not count molecules."""

from _p6_03 import ENERGY, FACTOR, FULL, GREY, STORE, WAY, box, door, page, words

from chb.figlib import figure


@figure("p6-03-error-q-is-a-number-of-molecules", size=(FULL, 3.0), kind="drawing",
        alt="On the left, crossed out, a small sample with q of 1.67 and a large one with a larger q. On the right, "
            "with a tick, the same two samples, and beside each the same two doors, one open and one open by two "
            "thirds: q is 1.67 for both.")
def f(c):
    page(c, FULL, 3.0)
    for side, x in enumerate((0.5, 7.2)):
        for j, n in enumerate((3, 12)):
            y = 4.75 if j == 0 else 1.2
            box(c, x, y, x + 2.6, y + (1.3 if j == 0 else 2.7), fill=STORE)
            for i in range(n):
                row, col = divmod(i, 4 if j else 3)
                c.circle((x + (0.4 if j else 0.65) + 0.6 * col + (0 if j else 0.05), y + (0.5 if j else 0.62) + 0.8 * row), 0.15, color=WAY,
                         width=0.5, fill=WAY)
            middle = y + (0.65 if j == 0 else 1.35)
            if side == 0:
                words(c, x + 2.85, middle, ("$q$ = 1.67 ?", "$q$ larger ?")[j], pos="right", color=ENERGY)
            else:
                door(c, x + 3.0, middle - 0.5, 1, w=0.55, h=1.0)
                door(c, x + 3.75, middle - 0.5, 0.67, w=0.55, h=1.0)
                words(c, x + 4.5, middle, "$q$ = 1.67", pos="right", color=FACTOR)
    c.segment((6.75, 0.9), (6.75, 6.9), color=GREY, width=0.7, dash="dashed")
    c.segment((0.6, 6.6), (0.9, 6.95), color=ENERGY, width=1.8)
    c.segment((0.6, 6.95), (0.9, 6.6), color=ENERGY, width=1.8)
    words(c, 1.15, 6.77, "wrong", pos="right", color=ENERGY)
    c.path([(7.25, 6.78), (7.4, 6.6), (7.7, 6.98)], color=FACTOR, width=1.8)
    words(c, 7.95, 6.77, "right", pos="right", color=FACTOR)
    words(c, 3.4, 0.5, "more molecules, more doors?")
    words(c, 10.0, 0.5, "more molecules, the same doors")

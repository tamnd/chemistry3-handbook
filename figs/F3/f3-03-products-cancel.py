"""F3, Chapter 3, fig:sca-products-cancel. Four cases for the signs of two errors and the sign of their product."""

from _f3_03 import MEAN, READ, tint

from chb.figlib import WIDE, figure

CELL, HIGH = 3.3, 1.45
assert sum(a * b for a in (1, -1) for b in (1, -1)) == 0


@figure("f3-03-products-cancel", size=(WIDE, 2.4), kind="drawing",
        alt="A table with two columns and two rows. The first reading is too high on the left and too low on the right, "
            "the second is too high in the upper row and too low in the lower row. The product of the errors is positive "
            "in the upper left and the lower right box and negative in the other two.")
def products_cancel(c):
    for col, one in enumerate((1, -1)):
        x = col * CELL
        c.label((x + CELL / 2, 2 * HIGH + 0.3), "e_1 > 0" if one > 0 else "e_1 < 0", pos="center")
        c.text((x + CELL / 2, 2 * HIGH + 0.78), "first too high" if one > 0 else "first too low")
        for row, two in enumerate((1, -1)):
            y = (1 - row) * HIGH
            plus = one * two > 0
            colour = READ if plus else MEAN
            c.polygon([(x, y), (x + CELL, y), (x + CELL, y + HIGH), (x, y + HIGH)], fill=tint(colour, 0.78),
                      color="ink", width=0.6)
            c.label((x + CELL / 2, y + 0.92 * HIGH / 1.3), "e_1 e_2 > 0" if plus else "e_1 e_2 < 0", pos="center",
                    color=colour)
            # the two errors as arrows from a common line
            for dx, e in ((-0.25, one), (0.25, two)):
                xx, mid = x + CELL / 2 + dx, y + 0.36
                c.arrow((xx, mid - 0.2 * e), (xx, mid + 0.2 * e), color="ink", width=1.0)
    for row, (words, sign) in enumerate((("second too high", ">"), ("second too low", "<"))):
        y = (1 - row) * HIGH + HIGH / 2
        c.text((-0.2, y + 0.2), words, pos="left", gap=0)
        c.label((-0.2, y - 0.25), f"e_2 {sign} 0", pos="left", gap=0)

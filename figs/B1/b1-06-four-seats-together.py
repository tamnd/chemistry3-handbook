"""B1, Chapter 6, fig:hbn-four-together. Nine molecules with four seats at three pressures. Drawn by hand, with the shares of the text."""

from _b1 import page
from _b1_06 import BRIGHT, four, words
from chb.figlib import FULL, figure

H = 2.3
PANELS = (("low pressure", ((0, 0), (1, 0), (0, 0), (0, 0), (4, 1), (0, 0), (1, 0), (0, 0), (0, 0))),
          ("middle pressure", ((0, 0), (4, 1), (1, 0), (4, 1), (0, 0), (1, 0), (3, 1), (1, 0), (4, 1))),
          ("high pressure", ((4, 1), (4, 1), (4, 1), (0, 0), (4, 1), (4, 1), (3, 1), (4, 1), (4, 1))))
TAKEN = [sum(g for g, _ in row) for _, row in PANELS]
assert TAKEN == [6, 18, 31]


@figure("b1-06-four-seats-together", size=(FULL, H), kind="particles",
        alt="Three boxes with nine molecules each. A molecule is a group of four seats, all square or all round. At low pressure eight molecules are square and nearly empty, and one is round and full: 6 of 36 seats are taken. At middle pressure five are square with none or one guest and four are round with three or four: 18 of 36. At high pressure eight are round: 31 of 36.")
def f(c):
    page(c, FULL, H)
    for k, ((name, row), n) in enumerate(zip(PANELS, TAKEN, strict=True)):
        x0, y0 = 0.3 + 4.4 * k, 1.3
        c.rounded_rect(x0, y0, x0 + 3.9, y0 + 4.2, 0.12, color="muted", width=0.9)
        for i, (guests, firm) in enumerate(row):
            seats = [(i + 2 * j + (j > 1)) % 4 for j in range(guests)] if guests < 3 else guests
            four(c, x0 + 0.75 + 1.2 * (i % 3), y0 + 3.45 - 1.35 * (i // 3), 0.52, seats, bool(firm))
        words(c, (x0 + 1.95, 0.9), name, "center", "ink")
        words(c, (x0 + 1.95, 0.42), f"{n} of 36 taken", "center", BRIGHT)

"""Q1, Chapter 6, fig:spi-summary-sign. The minus sign on the plane, the hole, the rows of the table and two clouds that cannot share a room."""

from _q1_06 import BACK, FULL, INK, SQUARE, WALL, base, density, frame, held, nucleus, page, pair, plane, second, text, tint

from chb.figlib import figure

H = 1.95


@figure("q1-06-summary-sign", size=(FULL, H), kind="drawing",
        alt="Four small pictures in a row. The square of two electrons with opposite signs on the two sides of the diagonal. A box with the hole around the first electron. The first three rows of the table with 2, 8 and 8 places. Two round clouds that touch.")
def four(c):
    page(c, FULL, H)
    y, s = 1.35, 2.5
    plane(c, 0.3, y, s, pair(-1, 1, 2), words=False)
    f = frame(c, (0, 1), (0, 3.4), (3.75, y, 6.25, y + s))
    base(c, f, (), words="")
    density(c, f, second(-1, 0.25), SQUARE, width=2.0, fill=True)
    held(c, f, 0.25, 3.2)
    for row, n in enumerate((2, 8, 8)):
        for i in range(8):
            if n == 2 and 0 < i < 7:
                continue
            x, yy = 7.0 + 0.36 * i, y + 1.55 - 0.5 * row
            c.path([(x, yy), (x + 0.32, yy), (x + 0.32, yy + 0.44), (x, yy + 0.44)], closed=True, color=WALL, fill=tint(SQUARE, 0.75), width=0.7)
    for x, k in ((10.95, "solid"), (12.45, "dashed")):
        for j in range(7):
            c.circle((x, y + s / 2), 0.76 * (1 - j / 7), n=60, color=None, fill=tint(SQUARE if k == "solid" else WALL, 0.88 - 0.1 * j), layer=BACK)
        c.circle((x, y + s / 2), 0.76, n=60, color=SQUARE if k == "solid" else WALL, width=0.9, dash=k)
        nucleus(c, x, y + s / 2, 0.08, words="")
    for x, w in ((1.55, "the sign"), (5.0, "the hole"), (8.44, "the rows"), (11.7, "the stone")):
        text(c, x, 0.65, w, INK, size="small")

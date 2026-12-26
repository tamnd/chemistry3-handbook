"""F7, Chapter 7, fig:apt-formula. The formula as a sheet with boxes, for the set 12, 0, 2 and the row A2."""

from _f7_07 import DARK, MIRROR, PAPER, RIGHT, ROWS, SAME, TURN, apart, page, row, square, tint

from chb.figlib import FULL, figure


@figure("f7-07-formula-with-boxes", size=(FULL, 2.7), kind="drawing",
        alt="A sheet with three columns for E, two C3 and three sigma v. The lines are the size of the class, 1, 2, 3, the set, 12, 0, 2, the row A2, 1, 1, minus 1, and the product, 12, 0, minus 6. The sum is 6. Divided by 6 it is 1.")
def sheet(c):
    page(c, FULL, 2.7)
    size, x, line = (1, 2, 3), (12, 0, 2), ROWS["C3v"]["A2"]
    product = [a * b * d for a, b, d in zip(size, x, line, strict=True)]
    total = sum(product)
    assert total == 6 and apart("C3v", x)[1] == 1
    left, top, w, h = 3.7, 5.55, 1.6, 0.86
    for k, (word, color) in enumerate((("E", SAME), ("2C_3", TURN), (r"3\sigma_\mathrm{v}", MIRROR))):
        c.label((left + (k + 0.5) * w, top + 0.35), word, pos="center", color=color)
    lines = (("size of the class", size), ("the set", x), ("the row", line), ("the three multiplied", product))
    for i, (word, values) in enumerate(lines):
        y = top - (i + 0.5) * h - (0.3 if i == 3 else 0)
        c.text((left - 0.25, y), word, pos="left", gap=0)
        for k, v in enumerate(values):
            a, b = left + k * w + 0.12, left + (k + 1) * w - 0.12
            square(c, (a, y - 0.27), (b, y + 0.27), color=DARK, fill=PAPER if i < 3 else tint(RIGHT, 0.85), width=0.9)
            c.label(((a + b) / 2, y), str(v), pos="center")
            if i in (1, 2):
                c.label(((a + b) / 2, y + h / 2), r"\times", pos="center", size="small", color="mutedtext")
    y = top - 3.5 * h - 0.3
    for k in (0, 1):
        c.label((left + (k + 1) * w, y), "+", pos="center", size="small")
    c.arrow((8.65, y), (9.25, y), color="muted", width=1.2)
    square(c, (9.4, y - 0.4), (10.4, y + 0.4), color=DARK, fill="white", width=1.1)
    c.label((9.9, y), str(total), pos="center", size="large")
    c.arrow((10.55, y), (11.35, y), color="muted", width=1.2)
    c.label((10.95, y + 0.4), r"/\,6", pos="center")
    c.circle((12.0, y), 0.48, color=RIGHT, fill="white", width=1.8)
    c.label((12.0, y), str(total // 6), pos="center", size="large")
    c.text((9.9, y - 0.75), "the sum", size="small")
    c.label((12.0, y - 0.85), "n(" + row("A2") + ")", pos="center", size="small")
    c.text((left - 0.25, 0.45), "Do this once for each row of the table.", pos="right", gap=0, color="mutedtext", size="small")

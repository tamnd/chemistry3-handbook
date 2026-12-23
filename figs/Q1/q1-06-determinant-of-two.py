"""Q1, Chapter 6, fig:spi-determinant-of-two. A row for each electron, a column for each state, a diagonal for each sign."""

from _q1_06 import BACK, INK, MINUS, PLUS, SQUARE, WALL, page, text, tint

from chb.figlib import figure

W, H = 4.4, 2.1


@figure("q1-06-determinant-of-two", size=(W, H), kind="drawing",
        alt="A table with two rows and two columns. The rows are electron 1 and electron 2, the columns are the state a and the state b. A full blue diagonal from the upper left to the lower right has the sign plus, "
            "a broken orange one from the upper right to the lower left has the sign minus.")
def two(c):
    page(c, W, H)
    xs, ys = (4.2, 6.9), (3.15, 1.55)
    for x, w in zip(xs, ("state $a$", "state $b$")):
        c.rounded_rect(x - 1.05, 0.9, x + 1.05, 3.8, 0.1, color=None, fill=tint(WALL, 0.9), width=0.5, layer=BACK)
        text(c, x, 3.95, w, INK, "above", gap=2, size="small")
    for y, w in zip(ys, ("electron 1", "electron 2")):
        text(c, 2.75, y, w, SQUARE, "left", gap=0, size="small")
    c.path([(xs[0] - 0.45, ys[0] + 0.27), (xs[1] + 0.75, ys[1] - 0.45)], color=tint(PLUS, 0.2), width=1.6)
    c.path([(xs[1] + 0.45, ys[0] + 0.27), (xs[0] - 0.75, ys[1] - 0.45)], color=tint(MINUS, 0.2), width=1.6, dash="dashed")
    for x, a in zip(xs, "ab"):
        for y, n in zip(ys, "12"):
            c.text((x, y), rf"$\psi_{a}({n})$", pos="center", size="large", gap=0, halo=True)
    for x in (3.0, 8.1):
        c.segment((x, 0.85), (x, 3.85), color=INK, width=1.0)
    c.text((8.45, 0.95), "$+$", pos="center", color=PLUS, size="Large", gap=0)
    c.text((2.65, 0.75), "$-$", pos="center", color=MINUS, size="Large", gap=0)
    text(c, 8.75, 0.95, r"$\psi_a(1)\,\psi_b(2)$", PLUS, "right", gap=0)
    text(c, 2.35, 0.75, r"$\psi_b(1)\,\psi_a(2)$", MINUS, "left", gap=0)

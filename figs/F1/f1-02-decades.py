"""F1, Chapter 2, fig:lgs-decades. One dot, ten, a hundred and a thousand: three steps of the same name."""

from _f1_02 import GREEN, RED

from chb.figlib import FULL, figure

STEP = 0.24


def block(c, x, columns, rows, top=6.0):
    """Dots in columns and rows, with the upper left corner at x and top. Returns how many."""
    for i in range(columns):
        for j in range(rows):
            c.circle((x + STEP * i, top - STEP * j), 0.085, n=12, fill=GREEN, color="none", width=0)
    return columns * rows


@figure("f1-02-decades", size=(FULL, 2.0), kind="drawing",
        alt="Four groups of dots: 1 dot, a column of 10, a square of 100 and a rectangle of 1,000. Between the groups are three "
            "arrows, and each says times 10.")
def decades(c):
    groups = ((0.0, 1, 1, "1", "10^0"), (3.4, 1, 10, "10", "10^1"), (7.0, 10, 10, "100", "10^2"), (12.6, 40, 25, "1{,}000", "10^3"))
    for x, columns, rows, n, p in groups:
        assert block(c, x, columns, rows) == int(n.replace("{,}", ""))
        mid = x + STEP * (columns - 1) / 2
        c.label((mid, 6.9), f"{n} = {p}" if columns > 1 else n, pos="center")
    for a, b in ((0.5, 2.9), (3.9, 6.5), (9.7, 12.1)):
        c.arrow((a, 5.6), (b, 5.6), color=RED, width=1.0)
        c.label(((a + b) / 2, 5.6), r"\times 10", pos="below", color=RED, gap=3)

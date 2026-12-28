"""E3, Chapter 11, fig:hur-tenth. A thousand squares, a hundred, ten and one."""

from _e3_11 import FULL, HEAT, LIVE, figure, page, words


@figure("e3-11-a-tenth-each-time", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A field of a thousand small squares, an arrow with the letter D, a field of a hundred squares, a second arrow with D, a row "
            "of ten squares, a third arrow with D, and one single square.")
def tenth(c):
    page(c, FULL, 1.95)
    s, y = 0.125, 2.75
    for x, cols, rows, name in ((2.75, 40, 25, "1000"), (7.05, 10, 10, "100"), (9.85, 10, 1, "10"), (12.55, 1, 1, "1")):
        for i in range(cols):
            for j in range(rows):
                a, b = x + (i - cols / 2) * s, y + (j - rows / 2) * s
                c.polygon([(a, b), (a + 0.8 * s, b), (a + 0.8 * s, b + 0.8 * s), (a, b + 0.8 * s)], fill=LIVE, color=None)
        words(c, x, 0.55, name)
    for a, b in ((5.4, 6.25), (7.95, 9.0), (10.7, 12.2)):
        c.arrow((a, y), (b, y), color=HEAT, width=1.8)
        words(c, (a + b) / 2, y + 0.35, "$D$", color=HEAT)

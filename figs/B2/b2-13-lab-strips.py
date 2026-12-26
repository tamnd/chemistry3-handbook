"""B2, Chapter 13, lab strips."""

from _b2_13 import DOWN, GATE, UP, page, tint, words

from chb.figlib import FULL, figure

H = 2.7


@figure("b2-13-lab-strips", size=(FULL, H), kind="drawing",
        alt="Five rows of paper strips over a ruler from 0 to 18 cm. The rows are 18, 12, 16.5, 9 and 6 cm long.")
def f(c):
    page(c, FULL, H)
    x0, k = 3.3, 0.545
    for v in range(19):
        big = v % 3 == 0
        c.segment((x0 + k * v, 0.75), (x0 + k * v, 1.05 if big else 0.92), color="ink", width=0.9)
        if big:
            words(c, x0 + k * v, 0.42, str(v))
            c.segment((x0 + k * v, 1.05), (x0 + k * v, 6.5), color="#E3E6EA", width=0.6)
    c.segment((x0, 0.75), (x0 + 18 * k, 0.75), color="ink", width=1.0)
    words(c, x0 - 0.35, 0.42, "cm", pos="left")
    for j, (name, row, total) in enumerate((("start", ((1, 12), (2, 3), (3, 3)), 18), ("strip 1 folded", ((1, 6), (2, 3), (3, 3)), 12), ("strip 2 folded", ((1, 12), (2, 1.5), (3, 3)), 16.5),
                                            ("all folded", ((1, 6), (2, 1.5), (3, 1.5)), 9), ("strip 1 out", ((2, 3), (3, 3)), 6))):
        y, x = 5.95 - 1.08 * j, x0
        assert sum(r[1] for r in row) == total
        words(c, x0 - 0.3, y, name, pos="left")
        for n, long in row:
            ink = (DOWN, UP, GATE)[n - 1]
            c.polygon([(x, y - 0.33), (x + k * long, y - 0.33), (x + k * long, y + 0.33), (x, y + 0.33)], fill=tint(ink, 0.7), color=ink, width=1.2)
            words(c, x + k * long / 2, y, str(n))
            x += k * long

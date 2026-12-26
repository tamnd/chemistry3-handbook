"""M1, Chapter 5, fig:flr-stand-on-a-unit. A marked unit in its chain and the two walks from it."""

from _m1_05 import ONE, TWO, page, squares, words

from chb.figlib import FULL, MARK, figure


@figure("m1-05-stand-on-a-unit", size=(FULL, 1.75), kind="particles",
        alt="A chain of 24 squares. One square, the ninth from the left, is marked. An arrow goes from it to the right end over 16 units, and another one to the left end over 9 units, each with the marked one. Below stands 9 plus 16 minus 1 is 24.")
def stand(c):
    page(c, FULL, 1.75)
    x, y, step = 0.9, 2.1, 0.475
    squares(c, x, y, 24, step, ONE)
    a, q = x + 8 * step, 0.72 * step
    m = a + step / 2
    c.polygon([(m - q / 2, y - q / 2), (m + q / 2, y - q / 2), (m + q / 2, y + q / 2), (m - q / 2, y + q / 2)], fill=TWO, color="ink", width=1.4, layer=MARK)
    c.segment((m, y + 0.25), (m, y + 1.25), color=TWO, width=0.9)
    for end, side, t in ((x + 24 * step, 1, "to the right end: 16 units"), (x, -1, "to the left end: 9 units")):
        c.arrow((m + side * 0.08, y + 0.7), (end, y + 0.7), color=TWO, width=1.2)
        words(c, (m + end) / 2, y + 1.1, t)
    words(c, m, y + 1.55, "marked", TWO)
    words(c, x + 12 * step, 0.75, "the marked one is counted twice: $9+16-1=24$")

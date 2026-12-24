"""F7, Chapter 3, fig:fbd-squares. A chess board of charges at rest and under a push."""

from _f7_03 import charge, page, pressed

from chb.figlib import FULL, figure


@figure("f7-03-squares-of-charge-pushed", size=(FULL, 2.7), kind="particles",
        alt="Two pictures of a net of squares with plus and minus in turn. Left at rest, right pressed from above and below, so that the rows lie nearer together. In both pictures four arrows go from the plus in the middle to its four neighbours, up, down, left and right. Up and down are equal and opposite, and so are left and right.")
def squares(c):
    page(c, FULL, 2.7)
    for x, dx, dy, words in ((3.3, 1.0, 1.0, "at rest"), (10.0, 1.08, 0.74, "under a push")):
        at = lambda i, j, x=x, dx=dx, dy=dy: (x + i * dx, 3.75 + j * dy)
        for k in range(-2, 3):
            c.segment(at(-2, k), at(2, k), color="light", width=1.2)
            c.segment(at(k, -2), at(k, 2), color="light", width=1.2)
        for i in range(-2, 3):
            for j in range(-2, 3):
                charge(c, at(i, j), 1 if (i + j) % 2 == 0 else -1)
        ways = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        assert sum(i * dx for i, j in ways) == 0 and sum(j * dy for i, j in ways) == 0
        for i, j in ways:
            c.arrow(at(0.2 * i / dx, 0.2 * j / dy), at(i - 0.23 * i / dx, j - 0.23 * j / dy), color="ink", width=1.8)
        c.text((x, 0.85), words)
        c.label((x, 0.35), r"\text{sum} = 0", pos="center", size="small")
    pressed(c, 10.0, 1.2 + 0.06, 6.24)

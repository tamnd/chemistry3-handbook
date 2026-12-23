"""S14, Chapter 2, fig:giv-nacl-is-a-count. One floor of 36 ions, cut as a square, a strip and a stair."""

from _s14_02 import MARK, STRUT, floor, page

from chb.figlib import FULL, figure

D = 0.62


def square(i, j):
    return 1 <= i <= 4 and 1 <= j <= 4


def strip(i, j):
    return i in (2, 3)


def stair(i, j):
    return j < 2 * (i // 2 + 1)


@figure("s14-02-nacl-is-a-count", size=(FULL, 1.85), kind="crystal",
        alt="The same floor of 36 ions three times. Cut out are a square of 16 ions, a strip of 12 ions, and a stair of 24 ions. In each piece the number of plus ions is equal to that of minus ions.")
def nacl_is_a_count(c):
    page(c, FULL, 1.85)
    for k, (inside, words) in enumerate(((square, "a square"), (strip, "a strip"), (stair, "a stair"))):
        x, y = 0.92 + 4.3 * k, 4.25
        cut = [(i, j) for i in range(6) for j in range(6) if inside(i, j)]
        assert sum((i + j) % 2 for i, j in cut) * 2 == len(cut)
        floor(c, x, y, 6, 6, D, r=(0.3, 0.44), pale=lambda i, j, test=inside: not test(i, j))
        for i, j in cut:
            u, v, h = x + D * j, y - D * i, D / 2
            for (a, b), p, q in (((0, 1), (h, -h), (h, h)), ((0, -1), (-h, -h), (-h, h)), ((1, 0), (-h, -h), (h, -h)), ((-1, 0), (-h, h), (h, h))):
                if (i + a, j + b) not in cut:
                    c.segment((u + p[0], v + p[1]), (u + q[0], v + q[1]), color=MARK, width=2.0)
        c.text((x + 2.5 * D, 0.35), STRUT + words)

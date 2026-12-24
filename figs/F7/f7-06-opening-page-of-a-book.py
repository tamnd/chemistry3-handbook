"""F7, Chapter 6, fig:chr-opening. The end of a book: four tables without a word, and one of them under a hand."""

import math

from _f7 import page
from _f7_06 import DARK, HEAD, PAPER, ROWS, flat, group, move, row, tint

from chb.figlib import FULL, figure

HAND = [(-1.5, -2.6), (-1.25, -1.2), (-1.55, -0.3), (-1.95, 0.45), (-1.75, 0.8), (-1.4, 0.55), (-1.05, 0.05), (-0.95, 0.9), (-0.9, 1.9), (-0.62, 2.05), (-0.45, 1.8),
        (-0.42, 0.95), (-0.32, 1.95), (-0.2, 2.35), (0.08, 2.4), (0.22, 2.1), (0.2, 0.98), (0.38, 1.75), (0.5, 2.05), (0.75, 2.05), (0.86, 1.75), (0.74, 0.85),
        (0.95, 1.3), (1.12, 1.5), (1.34, 1.42), (1.38, 1.15), (1.2, 0.3), (1.05, -0.8), (0.8, -1.5), (0.85, -2.6)]


def free(p, shape):
    """Is the point outside the shape, with room for a letter?"""
    if min(math.dist(p, q) for a, b in zip(shape, shape[1:] + shape[:1], strict=True) for q in [(a[0] + (b[0] - a[0]) * t / 9, a[1] + (b[1] - a[1]) * t / 9) for t in range(10)]) < 0.2:
        return False
    odd = sum((a[1] > p[1]) != (b[1] > p[1]) and p[0] < a[0] + (p[1] - a[1]) * (b[0] - a[0]) / (b[1] - a[1]) for a, b in zip(shape, shape[1:] + shape[:1], strict=True))
    return odd % 2 == 0


def printed(c, x, y, g, w=0.6, h=0.46, under=None):
    n = len(HEAD[g])

    def put(p, word):
        if under is None or free(p, under):
            c.label(p, word, pos="center", size="footnotesize", tick=True)

    c.segment((x, y), (x + 0.75 + n * w, y), width=0.9)
    c.segment((x, y - h), (x + 0.75 + n * w, y - h), width=0.6)
    put((x + 0.38, y - h / 2), group(g))
    for k, (many, name) in enumerate(HEAD[g]):
        put((x + 0.75 + (k + 0.5) * w, y - h / 2), move(name, many))
    for j, (r, line) in enumerate(ROWS[g].items()):
        put((x + 0.38, y - (j + 1.5) * h), row(r))
        for k, v in enumerate(line):
            put((x + 0.75 + (k + 0.5) * w, y - (j + 1.5) * h), str(v))
    c.segment((x, y - (len(ROWS[g]) + 1) * h), (x + 0.75 + n * w, y - (len(ROWS[g]) + 1) * h), width=0.9)


@figure("f7-06-opening-page-of-a-book", size=(FULL, 3.5), kind="drawing",
        alt="An open book. The left page has the character tables of C2h and D3. The right page has the table of C4v, and under it lies a hand that covers another table: only its name, a part of its lines and the end of its head can be seen.")
def opening(c):
    page(c, FULL, 3.5)
    c.path([(0.25, 0.45), (6.73, 0.25), (13.2, 0.45), (13.2, 8.45), (6.73, 8.25), (0.25, 8.45)], closed=True, color=DARK, fill="white", width=1.2)
    for k in (1, 2, 3):
        c.path([(0.25 - 0.05 * k, 0.45 - 0.06 * k), (6.73, 0.25 - 0.06 * k), (13.2 + 0.05 * k, 0.45 - 0.06 * k)], color="muted", width=0.6)
    c.segment((6.73, 0.25), (6.73, 8.25), color="muted", width=1.0)
    printed(c, 1.4, 7.4, "C2h", 0.8)
    printed(c, 1.4, 4.1, "D3", 0.95)
    printed(c, 7.6, 7.4, "C4v", 0.88)
    hand = flat(HAND, (10.0, 2.25), 1.02, 7)
    printed(c, 8.0, 3.6, "C3v", 0.95, under=hand)
    c.path(hand, closed=True, color=DARK, fill=tint("#D6A77A", 0.35), width=1.3, smooth=True)
    for a, b in (((-0.98, 0.1), (-0.6, 0.35)), ((-0.42, 0.95), (-0.38, 0.45)), ((0.2, 0.95), (0.17, 0.5)), ((0.74, 0.85), (0.66, 0.4))):
        c.segment(*flat([a, b], (10.0, 2.25), 1.02, 7), color=tint(DARK, 0.4), width=0.8)
    c.text((3.5, 0.75), "396", size="footnotesize", tick=True, color="mutedtext")
    assert PAPER and len(ROWS["C3v"]) == 3

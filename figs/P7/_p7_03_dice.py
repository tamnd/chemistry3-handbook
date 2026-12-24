"""Shared by the two figures of the dice lab of P7, Chapter 3: the sheet of 36 fields, and one run with a fixed start."""

import random

from _p7 import ANION, CATION, STRUT


def ring(row, col):
    """The ring of a field: 1, 2 or 3."""
    return int(max(abs(row - 3.5), abs(col - 3.5)) + 0.5)


assert [sum(ring(r, k) == n for r in range(1, 7) for k in range(1, 7)) for n in (1, 2, 3)] == [4, 12, 20]


def run(start=1923, times=20):
    """Twenty moments of the lab: a list of moments, each a list of (sign, row, column)."""
    rng = random.Random(start)

    def throw():
        return rng.randint(1, 6), rng.randint(1, 6)
    out = []
    for _ in range(times):
        marks = [(-1, *throw()) for _ in range(3)]
        for _ in range(2):
            f = throw()
            if ring(*f) == 1 or (ring(*f) == 2 and rng.randint(1, 6) <= 2):
                f = throw()
            marks.append((1, *f))
        out.append(marks)
    return out


def count(moments):
    """[[minus, plus] for the three rings]"""
    out = [[0, 0], [0, 0], [0, 0]]
    for marks in moments:
        for sign, r, k in marks:
            out[ring(r, k) - 1][sign > 0] += 1
    return out


assert count(run()) == [[7, 1], [18, 12], [35, 27]]
assert sum(not any(ring(r, k) == 1 for _, r, k in m) for m in run()) == 13


def sheet(c, x, y, a, numbers=True):
    """The 6 by 6 fields with the side a. (x, y) is the upper left corner. Gives the place of the middle of a field."""
    for k in range(7):
        c.segment((x + a * k, y), (x + a * k, y - 6 * a), color="muted", width=0.5)
        c.segment((x, y - a * k), (x + 6 * a, y - a * k), color="muted", width=0.5)
    for n in (1, 2, 3):
        c.path([(x + (3 - n) * a, y - (3 - n) * a), (x + (3 + n) * a, y - (3 - n) * a), (x + (3 + n) * a, y - (3 + n) * a),
                (x + (3 - n) * a, y - (3 + n) * a)], closed=True, width=1.4)
    if numbers:
        for k in range(6):
            c.text((x + a * (k + 0.5), y + 0.25), STRUT + str(k + 1))
            c.text((x - 0.25, y - a * (k + 0.5)), STRUT + str(k + 1))
    c.circle((x + 3 * a, y - 3 * a), 0.11, color=CATION, fill=CATION)

    def place(row, col):
        return x + a * (col - 0.5), y - a * (row - 0.5)
    return place


def mark(c, x, y, sign, r=0.09, width=1.3):
    """A minus or a plus, as a pen writes it into a field."""
    ink = CATION if sign > 0 else ANION
    c.segment((x - r, y), (x + r, y), color=ink, width=width)
    if sign > 0:
        c.segment((x, y - r), (x, y + r), color=ink, width=width)


__all__ = ["count", "mark", "ring", "run", "sheet"]

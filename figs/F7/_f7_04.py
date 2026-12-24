"""Shared by the figures of F7, Chapter 4: the six moves of ammonia as changes of places, the triangle of card, and tables of products.

The three places 1, 2, 3 lie on the table at 0, 120 and 240 degrees, and the mirror sk goes through place k. A state is what lies on
the places, as "abc". A table has the second move in the row and the first one in the column. Nobody types a product: it is computed here.
"""

import itertools

import numpy as np
from _f7 import MIRROR, SAME, TURN, mark, tint
from _f7_01 import DARK, PAPER, SHADE, flat, polar

PLACE = (0, 120, 240)
MOVE = {"E": (0, 1, 2), "C3": (1, 2, 0), "C3^2": (2, 0, 1), "s1": (0, 2, 1), "s2": (2, 1, 0), "s3": (1, 0, 2)}     # place k goes to place MOVE[k]
SIX = tuple(MOVE)
TEX = {"E": "E", "C3": "C_3", "C3^2": "C_3^2", "s1": r"\sigma_1", "s2": r"\sigma_2", "s3": r"\sigma_3"}
KIND = {"E": SAME, "C": TURN, "s": MIRROR}
SOFT = {SAME: "#E5E7EB", TURN: tint(TURN, 0.82), MIRROR: tint(MIRROR, 0.78)}


def then(q, r):
    """The product q r: first r, then q."""
    a, b = MOVE[q], MOVE[r]
    return next(n for n, m in MOVE.items() if m == tuple(a[k] for k in b))


def back(q):
    return next(n for n in SIX if then(n, q) == "E")


def moved(state, name):
    """What lies on the places after the move."""
    out = [""] * 3
    for k, letter in enumerate(state):
        out[MOVE[name][k]] = letter
    return "".join(out)


def product(names):
    """The table of a list of moves of ammonia: rows q, columns r."""
    return [[then(q, r) for r in names] for q in names]


def soft(name):
    return SOFT[KIND[name[0]]]


def card(c, at, state="abc", r=1.0, over=False, turn=0.0, size="", places=False, lines=False, dot=True, faint=False):
    """The triangle of card with a letter in each corner. over=True shows its back, darker and without the dot. turn is a further turn."""
    x, y = at
    if lines:
        for k, a in enumerate(PLACE):
            c.segment(polar(1.35 * r, a, at), polar(0.85 * r, a + 180, at), color=MIRROR, width=1.0, dash="dashed")
            c.label(polar(0.85 * r + 0.24, a + 180, at), rf"\sigma_{k + 1}", pos="center", color=MIRROR, size="small")
    c.path([polar(r, a + turn, at) for a in PLACE], closed=True, color="muted" if faint else DARK, fill="white" if faint else SHADE if over else PAPER,
           width=1.1, dash="dashed" if faint else "solid")
    if dot and not over and not faint:
        c.circle((x, y), 0.055 * r + 0.02, fill=DARK, color=None)
    for a, letter in zip(PLACE, state, strict=True):
        c.text(polar(0.62 * r, a + turn, at), letter, size=size, tick=True, color="muted" if faint else "ink")
    if places:
        for k, a in enumerate(PLACE):
            c.text(polar(1.0 * r + (0.62 if lines else 0.26), a + (9 if lines else 0), at), str(k + 1), size="small", color="mutedtext")


def grid(c, x, y, names, entries, cell=0.8, tex=TEX, shade=None, hidden=(), wrong=(), rows=None, size="", head=None):
    """A table of products with its upper left corner at (x, y). entries is a list of rows of names. shade(q, r, name) gives the fill of a
    box or None. hidden has pairs (row, column) that stay empty, and wrong has pairs with a red ring. Gives the place of a box."""
    rows = rows or names
    n, m = len(names), len(rows)
    head = head or cell

    def box(i, j):
        return x + head + (j + 0.5) * cell, y - head - (i + 0.5) * cell

    for i, j in itertools.product(range(m), range(n)):
        name = entries[i][j]
        fill = shade(i, j, name) if shade and (i, j) not in hidden else None
        a, b = box(i, j)
        if fill:
            c.path([(a - cell / 2, b - cell / 2), (a + cell / 2, b - cell / 2), (a + cell / 2, b + cell / 2), (a - cell / 2, b + cell / 2)], closed=True, color=None, fill=fill)
    right, low = x + head + n * cell, y - head - m * cell
    for k in range(n + 1):
        c.segment((x + head + k * cell, y), (x + head + k * cell, low), color=DARK if k in (0, n) else "muted", width=1.1 if k == 0 else 0.5)
    for k in range(m + 1):
        c.segment((x, y - head - k * cell), (right, y - head - k * cell), color=DARK if k in (0, m) else "muted", width=1.1 if k == 0 else 0.5)
    for j, r in enumerate(names):
        c.label((box(0, j)[0], y - head / 2), tex[r], pos="center", color=colour(r), size=size)
    for i, q in enumerate(rows):
        c.label((x + head / 2, box(i, 0)[1]), tex[q], pos="center", color=colour(q), size=size)
    for i, j in itertools.product(range(m), range(n)):
        if (i, j) not in hidden and entries[i][j]:
            c.label(box(i, j), tex[entries[i][j]], pos="center", size=size)
        if (i, j) in wrong:
            c.circle(box(i, j), 0.42 * cell, color="#BE123C", width=1.6)
    return box


def colour(name):
    return {"C": TURN, "s": MIRROR, "S": "#0D9488", "i": "#86198F"}.get(name[0], SAME) if name[0] in "CsSiE" else "ink"


def square(c, p, q, **kw):
    """A box from its lower left corner p to its upper right corner q."""
    c.path([p, (q[0], p[1]), q, (p[0], q[1])], closed=True, **kw)


def mattress(c, at, turned=False, over=False, w=2.4, h=1.15, r=0.09):
    """A mattress from above, with the head end to the right. The mark is sewn on one side at one corner: turned puts it at the other end, and
    over puts it on the lower side, as an open ring."""
    x, y = at
    square(c, (x - w / 2, y - h / 2), (x + w / 2, y + h / 2), color=DARK, fill=SHADE if over else PAPER, width=1.1)
    for k in (-1, 1):                                                                    # the seams
        c.segment((x - w / 2 + 0.12, y + k * h / 6), (x + w / 2 - 0.12, y + k * h / 6), color="light", width=0.8)
    sx, sy = (-1, -1) if turned and not over else (1, -1) if over and not turned else (-1, 1) if over else (1, 1)
    p = (x + sx * (w / 2 - 0.24), y + sy * (h / 2 - 0.22))
    c.circle(p, r, fill="white" if over else "#BE123C", color="#BE123C", width=1.2)


ROLL = {"E": (False, False), "X": (False, True), "Y": (True, True), "Z": (True, False)}            # turned end to end, over
BED = {"E": "E", "X": "C_2(x)", "Y": "C_2(y)", "Z": "C_2(z)"}


def roll(q, r):
    """The product of two moves of the mattress. Each is a pair of yes and no, and two yes make a no."""
    pair = tuple(a != b for a, b in zip(ROLL[q], ROLL[r], strict=True))
    return next(n for n, p in ROLL.items() if p == pair)


def hydrogen(c, at, r, marked=None, size=0.24):
    """Ammonia from above, on its side with nitrogen: three hydrogen atoms at the places."""
    from chb.figlib import elements
    for k, a in enumerate(PLACE):
        p = polar(r, a, at)
        c.segment(at, p, width=1.3)
        elements.atom(c, p, "H", size)
        if marked == k:
            c.circle(p, size + 0.09, color="#BE123C", width=1.6)
    elements.atom(c, at, "N", size * 1.25)


def check():
    from _f7_groups import GROUP, close, mirror, mul, turn
    line = {n: mirror((-np.sin(np.radians(a)), np.cos(np.radians(a)), 0)) for n, a in (("s1", 0), ("s2", 120), ("s3", 240))}
    m = {"E": turn(1), "C3": turn(3), "C3^2": turn(3, k=2), **line}
    assert all(close(mul(m[q], m[r]), m[then(q, r)]) for q in SIX for r in SIX) and len(GROUP["C3v"]) == 6
    assert then("s1", "C3") == "s2" and then("C3", "s1") == "s3" and moved(moved("abc", "C3"), "s1") == "cba"
    assert sum(then(q, r) == then(r, q) for q in SIX for r in SIX) == 18
    assert all(sorted(row) == sorted(SIX) for row in product(SIX))
    assert roll("X", "Z") == "Y" and all(roll(q, q) == "E" for q in ROLL)
    a = {"X": turn(2, (1, 0, 0)), "Y": turn(2, (0, 1, 0)), "Z": turn(2), "E": turn(1)}
    assert all(close(mul(a[q], a[r]), a[roll(q, r)]) for q in ROLL for r in ROLL)
    print("the tables of Chapter 4, by places and by matrices: checked")


__all__ = ["BED", "DARK", "MIRROR", "MOVE", "PAPER", "PLACE", "ROLL", "SAME", "SHADE", "SIX", "SOFT", "TEX", "TURN", "back", "card", "colour", "flat", "grid",
           "hydrogen", "mark", "mattress", "moved", "polar", "product", "roll", "soft", "square", "then", "tint"]

if __name__ == "__main__":
    check()

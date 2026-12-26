"""Shared by the figures of F7, Chapter 6: patterns of signs on a triangle, a clock and a wheel, ammonia with the arrow, the wheel and the pair,
a page of numbers, and small signs. Nobody types a character: each one comes from _f7_groups.py, and each pattern is moved by a program.

    six(c, (2, 2), 1.3, (1, -1, 1, -1, 1, -1))             # the six fields of a triangle with one corner to the right
    six_moved(marks, "s1")                                 # the same marks after a move
    clock(c, (2, 2), 0.9, back=True)                       # as it looks in a mirror
"""

import math

import numpy as np
from _f7 import DASH, INVERSION, MIRROR, RIGHT, SAME, TURN, WRONG, _spot, around, colour, group, mark, move, page, row, table, tint
from _f7_01 import DARK, PAPER, SHADE, cross, flat, hook, polar
from _f7_04 import PLACE, SIX, TEX, square, then
from _f7_05 import ATOM, THREE, TWO, X, Y, Z, cross_axes, pattern, spot3
from _f7_groups import CLASS, GROUP, HEAD, ROWS

from chb.figlib import elements, models, molecules

M = "\N{MINUS SIGN}"
FRONT = {"s1": 0, "s2": 120, "s3": 240}                                          # the angle of each mirror line
PLUS_FILL, MINUS_FILL = tint(TURN, 0.72), "white"
KIND = {"E": SAME, "C": TURN, "s": MIRROR}


def signs(numbers):
    """A list of numbers for words: 1, 1, -1 with a real minus."""
    return ", ".join(str(n).replace("-", M) for n in numbers)


def six_moved(marks, name):
    """The six marks after a move of ammonia. Mark k stands at the angle 60 k - 30."""
    out = [0] * 6
    for k, v in enumerate(marks):
        to = k + {"E": 0, "C3": 2, "C3^2": 4}[name] if name in ("E", "C3", "C3^2") else round(FRONT[name] / 30) + 1 - k
        out[to % 6] = v
    return tuple(out)


def six(c, at, r, marks, dots=False, numbers=False, size="", back=False):
    """A triangle with one corner to the right and six marks, against the clock from the lower side of this corner. dots=True puts the marks on
    dots as in the lab, else each mark fills a field."""
    corner = [polar(r, a, at) for a in PLACE]
    middle = [polar(r / 2, a, at) for a in (300, 60, 180)]
    if not dots:
        for k, v in enumerate(marks):
            a, b = (middle[0], corner[0]) if k == 0 else (corner[k // 2], middle[k // 2 + 1 if k // 2 < 2 else 0]) if k % 2 else (middle[k // 2], corner[k // 2])
            fill = "white" if v == 0 else PLUS_FILL if v > 0 else "white"
            c.path([at, a, b], closed=True, color="muted", fill=fill, width=0.6)
    c.path(corner, closed=True, color=DARK, fill=(SHADE if back else PAPER) if dots else None, width=1.2)
    for k, v in enumerate(marks):
        if dots:
            side = polar(r, 120 * (k // 2), at)
            other = polar(r, 120 * (k // 2) + (120 if k % 2 else -120), at)
            t = 0.25
            p = (side[0] + t * (other[0] - side[0]), side[1] + t * (other[1] - side[1]))
            p = (p[0] + 0.12 * (at[0] - p[0]), p[1] + 0.12 * (at[1] - p[1]))
            c.circle(p, 0.07, fill=DARK, color=None)
            if numbers:
                q = (p[0] + 0.24 * (at[0] - p[0]), p[1] + 0.24 * (at[1] - p[1]))
                c.label(q, str(k + 1), pos="center", size=size)
            elif v:
                q = (p[0] + 0.24 * (at[0] - p[0]), p[1] + 0.24 * (at[1] - p[1]))
                c.label(q, "+" if v > 0 else "-", pos="center", size=size, color=TURN if v > 0 else MIRROR)
        elif v:
            c.label(polar(0.42 * r, 60 * k - 30, at), "+" if v > 0 else "-", pos="center", size=size)


def clock(c, at, r, back=False, squash=(1.0, 1.0), hour=70, minute=-50, arrow=True, numbers=True, sense=-1, faint=False):
    """A clock. back=True shows it as in a mirror: the numbers on the other side and the arrow of the hands reversed. squash makes it lie or
    stand at a slant. The arrow outside shows the way of the hands."""
    f, (sx, sy) = -1 if back else 1, squash

    def p(q, deg):
        a = math.radians(deg)
        return at[0] + sx * f * q * math.cos(a), at[1] + sy * q * math.sin(a)

    c.path([p(r, 6 * k) for k in range(61)], color=DARK, fill="white" if faint else PAPER, width=1.4, dash="dashed" if faint else "solid")
    for k in range(12):
        c.segment(p(0.86 * r, 30 * k), p(0.95 * r, 30 * k), width=0.8, color=DARK)
    if numbers:
        for word, deg in (("12", 90), ("3", 0), ("6", 270), ("9", 180)):
            c.text(p(0.68 * r, deg), word, size="small", tick=True)
    c.segment(at, p(0.42 * r, hour), width=2.4, color=DARK)
    c.segment(at, p(0.55 * r, minute), width=1.4, color=DARK)
    if arrow:
        t = np.linspace(150, 60, 24) if sense < 0 else np.linspace(60, 150, 24)
        c.path([p(1.2 * r, a) for a in t], color=TURN, width=1.8, arrow="->")


def ammonia3(c, v, more=(), scale_atoms=1.0):
    """Ammonia in space with z upright and a hydrogen atom on the side of x, seen with v = (turn, tilt, scale, at)."""
    mol = molecules.structure("structures/ammonia.yaml")
    a, b = 0.9377, 0.3816
    xyz = np.array([(0, 0, 0)] + [(a * math.sin(math.radians(t)), -b, a * math.cos(math.radians(t))) for t in PLACE])
    models.molecule(c, mol, v[0], v[1], scale=v[2], at=v[3], xyz=xyz, more=list(more))


def dart(c, v, tail, head, color, width=2.0, dash="solid", lift=0.0):
    """An arrow in the axes x, y, z as a part with its depth."""
    (p, a), (q, b) = spot3(tail, v), spot3(head, v)
    return [((a + b) / 2 + lift, lambda: c.arrow(p, q, color=color, width=width, dash=dash))]


def wheel(c, v, z, r, sense=1, color=INVERSION, width=2.0, dash="solid", lift=0.0, start=20, by=300):
    """A flat bent arrow round the axis z at the height z. sense = 1 is against the clock from above."""
    angles = np.radians(start + sense * np.linspace(0, by, 40))
    pts = [spot3((r * math.cos(t), r * math.sin(t), z), v) for t in angles]
    out = []
    for k in range(0, 39, 3):
        part = pts[k:k + 4]
        last = k + 4 >= 39
        out.append((sum(q for _, q in part) / len(part) + lift, lambda part=part, last=last: c.path(
            [p for p, _ in part], color=color, width=width, dash=dash, arrow="->" if last else "")))
    return out


def box(c, p, q, words, color=DARK, fill=PAPER, size="", width=1.0, text=None, dash="solid"):
    """A box with words, one line for each part of a list."""
    square(c, p, q, color=color, fill=fill, width=width, dash=dash)
    lines = [words] if isinstance(words, str) else list(words)
    x, y = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    for k, w in enumerate(lines):
        c.text((x, y + 0.46 * ((len(lines) - 1) / 2 - k)), w, size=size, color=text or "ink")


def numbers(c, x, y, rows, cell=(0.9, 0.62), heads=(), side=(), size="", shade=None, head_colours=(), hidden=()):
    """A plain table of numbers with its upper left corner at (x, y), and lines like a printed one. Gives the place of a number."""
    w, h = cell
    n = len(rows[0])

    def at(i, j):
        return x + (j + 0.5) * w, y - (i + 0.5) * h

    for i, line in enumerate(rows):
        for j, value in enumerate(line):
            p = at(i, j)
            fill = shade(i, j) if shade else None
            if fill:
                square(c, (p[0] - w / 2, p[1] - h / 2), (p[0] + w / 2, p[1] + h / 2), color=None, fill=fill)
            c.label(p, "?" if (i, j) in hidden else value if isinstance(value, str) else str(value), pos="center", size=size)
    for j, word in enumerate(heads):
        c.label((x + (j + 0.5) * w, y + 0.55 * h), word, pos="center", size=size, color=head_colours[j] if head_colours else "ink")
    for i, word in enumerate(side):
        c.label((x - 0.5 * w, at(i, 0)[1]), word, pos="center", size=size)
    c.segment((x - (w if side else 0), y), (x + n * w, y), width=0.8)
    return at


def crossed(name):
    """The two rows and the sum over the moves for each pair of rows of a table: (row, row, the parts, the sum)."""
    out, rows = [], list(ROWS[name])
    for i, a in enumerate(rows):
        for b in rows[i:]:
            parts = [k * p * q for (k, _), p, q in zip(HEAD[name], ROWS[name][a], ROWS[name][b], strict=True)]
            out.append((a, b, parts, sum(parts)))
    return out


def check():
    e = (1, 1, -1, -1, 0, 2)
    assert six_moved((1, 2, 3, 4, 5, 6), "C3") == (5, 6, 1, 2, 3, 4) and six_moved((1, 2, 3, 4, 5, 6), "s1") == (2, 1, 6, 5, 4, 3)
    for q in SIX:
        for r in SIX:
            assert six_moved(six_moved(e, r), q) == six_moved(e, then(q, r)), (q, r)
    assert [s for *_, s in crossed("C3v")] == [6, 0, 0, 6, 0, 6]
    assert np.allclose(sum(TWO.values()), 0, atol=1e-6) and np.allclose(sum(ATOM.values()) / 6, 1 / 3)
    print("the patterns of Chapter 6: checked")


__all__ = [
    "ATOM",
    "CLASS",
    "DARK",
    "DASH",
    "FRONT",
    "GROUP",
    "HEAD",
    "INVERSION",
    "KIND",
    "MIRROR",
    "PAPER",
    "PLACE",
    "RIGHT",
    "ROWS",
    "SAME",
    "SHADE",
    "SIX",
    "TEX",
    "THREE",
    "TURN",
    "TWO",
    "WRONG",
    "M",
    "X",
    "Y",
    "Z",
    "_spot",
    "ammonia3",
    "around",
    "box",
    "clock",
    "colour",
    "cross",
    "cross_axes",
    "crossed",
    "dart",
    "elements",
    "flat",
    "group",
    "hook",
    "mark",
    "move",
    "numbers",
    "page",
    "pattern",
    "polar",
    "row",
    "signs",
    "six",
    "six_moved",
    "spot3",
    "square",
    "table",
    "then",
    "tint",
    "wheel",
]

if __name__ == "__main__":
    check()

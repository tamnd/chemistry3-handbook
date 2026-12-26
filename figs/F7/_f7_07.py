"""Shared by the figures of F7, Chapter 7: sets of characters that are taken apart, and coloured corners that are counted. Nobody types a
result: the formula, the turns and the heaps are computed here.

    apart("C3v", (12, 0, 2))                               # [3, 1, 4] as fractions
    octahedron(c, (28, 24, 0.9, (2, 2)), "RRBBBB")         # the points 1 to 6 with their colours
    len(heaps("RRBBBB"))                                   # 2

The points of the octahedron: opposite ones add up to 7. 1 is up, 2 lies on x and 3 on y, so that 1, 2, 3 go against the clock when one looks at
their face from outside. The net of the lab has the same sense. In a word like "RBBGGR" the letters stand for the points 1 to 6 in this order.
"""

import itertools
import math
from fractions import Fraction

import numpy as np
from _f7_06 import CLASS, DARK, GROUP, HEAD, KIND, MIRROR, PAPER, PLACE, RIGHT, ROWS, SAME, SHADE, TURN, WRONG, M, ammonia3, around, box, cross, dart
from _f7_06 import group, hook, mark, move, numbers, page, polar, row, spot3, square, table, tint
from _f7_groups import act, chars, fall

POINT = {1: (0, 0, 1), 2: (1, 0, 0), 3: (0, 1, 0), 4: (0, -1, 0), 5: (-1, 0, 0), 6: (0, 0, -1)}
BALL = {"R": "#BE123C", "B": "#A9C6F5", "G": "#4FA36B"}
EDGES = [(a, b) for a, b in itertools.combinations(POINT, 2) if a + b != 7]
FACES = [f for f in itertools.combinations(POINT, 3) if all(a + b != 7 for a, b in itertools.combinations(f, 2))]
AMMONIA = ("A1", "A2", "E")
SLIP = (15, 0, 1, 1, -1, -3, 0, 3, -1, 5)
BODY = {"I": "RBGGBR", "II": "RBBGGR", "III": "RBGRGB", "IV": "RBRGGB"}                  # the four bodies of the lab, points 1 to 6


def apart(g, x, weigh=True):
    """How often each row is in the set x. weigh=False counts each class once, which is an error."""
    h = len(GROUP[g])
    return [Fraction(sum((k if weigh else 1) * a * b for (k, _), a, b in zip(HEAD[g], x, line, strict=True)), h) for line in ROWS[g].values()]


def mixed(q, tex=True):
    """A fraction for a label: 7/3 becomes 2 and a third."""
    q = Fraction(q)
    if q.denominator == 1:
        return str(q)
    whole, rest = divmod(abs(q), 1)
    return ("-" if q < 0 else "") + (str(whole) if whole else "") + rf"\tfrac{{{rest.numerator}}}{{{rest.denominator}}}"


def drawings(word):
    return sorted({"".join(p) for p in itertools.permutations(word)})


def places(m, points):
    """Where each point goes: a tuple of numbers from 0."""
    keys = list(points)
    return tuple(min(range(len(keys)), key=lambda j: math.dist(points[keys[j]], act(m, points[k]))) for k in keys)


def after(word, perm):
    out = [""] * len(word)
    for k, letter in enumerate(word):
        out[perm[k]] = letter
    return "".join(out)


OCTA = {name: [places(m, POINT) for m in moves] for (_, name), moves in zip(HEAD["O"], CLASS["O"], strict=True)}


def left(word, perms):
    """The drawings that each of these moves leaves as it is."""
    return [[w for w in drawings(word) if after(w, p) == w] for p in perms]


def heaps(word, perms=None):
    """The drawings in heaps: one heap for each thing."""
    perms = perms or [p for c in OCTA.values() for p in c]
    todo, out = set(drawings(word)), []
    while todo:
        w = min(todo)
        heap = {after(w, p) for p in perms}
        out.append(sorted(heap))
        todo -= heap
    return out


def ball(c, p, letter, r=0.2, number="", size="small"):
    """A coloured ball. The red one is dark, the blue one is light, and the green one has a white dot."""
    c.circle(p, r, fill=BALL[letter], color=DARK, width=0.8)
    if number:
        c.text(p, str(number), size=size, color="white" if letter == "R" else "ink")
    elif letter == "G":
        c.circle(p, 0.3 * r, fill="white", color=None)


def rims(p, q, r):
    """The line from p to q without the parts that lie inside the balls at its two ends."""
    d = math.dist(p, q)
    s = min(r / d, 0.5)
    return tuple(a + s * (b - a) for a, b in zip(p, q, strict=True)), tuple(b + s * (a - b) for a, b in zip(p, q, strict=True))


def octahedron(c, v, word, r=0.2, numbered=False, faces=(), body=False, width=1.1, rods=False):
    """An octahedron with coloured corners, seen with v = (turn, tilt, scale, at). faces are faces with a tint, body=True closes it like paper."""
    spot = {k: spot3(p, v) for k, p in POINT.items()}
    centre = spot3((0, 0, 0), v)[1]

    def front(f):
        return sum(spot[k][1] for k in f) / 3 > centre + 1e-6

    if body:
        for f in FACES:
            if front(f):
                c.path([spot[k][0] for k in f], closed=True, color=None, fill=PAPER)
    for f in sorted(faces, key=front):
        c.path([spot[k][0] for k in f], closed=True, color=None, fill="#F6E3B4", opacity=0.9)
    parts = []
    for a, b in EDGES:
        seen = any(front(f) for f in FACES if a in f and b in f)
        if body and not seen:
            continue
        z = (spot[a][1] + spot[b][1]) / 2 if seen else -50
        parts.append((z, lambda a=a, b=b, seen=seen: c.segment(*rims(spot[a][0], spot[b][0], r), color=DARK if seen else "muted", width=width if seen else 0.7)))
    if rods:
        for a in (1, 2, 3):
            parts.append((-60, lambda a=a: c.segment(spot[a][0], spot[7 - a][0], color="light", width=0.8, dash="dashed")))
    for k, letter in zip(POINT, word, strict=True):
        behind = body and not any(front(f) for f in FACES if k in f)
        if not behind:
            parts.append((spot[k][1] + 0.3, lambda k=k, letter=letter: ball(c, spot[k][0], letter, r, k if numbered else "")))
    for _, draw in sorted(parts, key=lambda t: t[0]):
        draw()
    return {k: p for k, (p, _) in spot.items()}


def three(c, x, y, values, heads=True, names=("E", "2C_3", r"3\sigma_\mathrm{v}"), cell=(0.95, 0.6), side="", size="", color="ink", fill=None):
    """One line of three numbers for the classes of ammonia. Gives the right end."""
    w, h = cell
    for k, v in enumerate(values):
        p = (x + (k + 0.5) * w, y - 0.5 * h)
        if fill:
            square(c, (p[0] - w / 2, p[1] - h / 2), (p[0] + w / 2, p[1] + h / 2), color=None, fill=fill)
        c.label(p, v if isinstance(v, str) else str(v), pos="center", size=size, color=color)
        if heads:
            c.label((p[0], y + 0.33), names[k], pos="center", size=size, color=(SAME, TURN, MIRROR)[k])
    if side:
        c.label((x - 0.15, y - 0.5 * h), side, pos="left", gap=0, size=size)
    return x + len(values) * w


def blocks(c, x, y, n, w, h, first):
    """Four blocks behind a table that was doubled: the one at the lower right has the opposite sign."""
    for i, j in itertools.product((0, 1), repeat=2):
        a, b = x + first + j * n * w, y - h * (1 + i * n)
        square(c, (a + 0.04, b - n * h + 0.04), (a + n * w - 0.04, b - 0.04), color=None, fill=tint(MIRROR, 0.8) if i and j else tint(TURN, 0.86))


def check():
    assert [f for f in apart("C3v", (12, 0, 2))] == [3, 1, 4] and mixed(Fraction(7, 3)) == r"2\tfrac{1}{3}"
    assert fall("Oh", SLIP) == {"A1g": 1, "Eg": 1, "T2g": 1, "T1u": 2, "T2u": 1}
    assert [len(heaps(w)) for w in ("RRBBBB", "RRRBBB", "RRBBGG")] == [2, 2, 6]
    assert [len(left("RRBBBB", c)[0]) for c in OCTA.values()] == [15, 0, 3, 1, 3]
    a, b, d = (np.array(POINT[k]) for k in (1, 2, 3))
    assert np.linalg.det([a, b, d]) > 0 and len(EDGES) == 12 and len(FACES) == 8
    table_of = {"I": (1, 6, 2, 5, 3, 4)}
    assert table_of and len({frozenset(h) for w in BODY.values() for h in heaps("RRBBGG") if w in h}) == 4
    turned = [p for c in OCTA.values() for p in c]
    mirrored = after(BODY["III"], places(((1, 0, 0), (0, -1, 0), (0, 0, 1)), POINT))
    assert BODY["IV"] in {after(mirrored, p) for p in turned} and BODY["IV"] not in {after(BODY["III"], p) for p in turned}
    print("the counts of Chapter 7: checked")


__all__ = ["AMMONIA", "BALL", "BODY", "CLASS", "DARK", "EDGES", "FACES", "GROUP", "HEAD", "KIND", "MIRROR", "OCTA", "PAPER", "PLACE", "POINT", "RIGHT", "ROWS", "SAME",
           "SHADE", "SLIP", "TURN", "WRONG", "M", "act", "after", "ammonia3", "apart", "around", "ball", "blocks", "box", "chars", "cross", "dart", "drawings",
           "fall", "group", "heaps", "hook", "left", "mark", "mixed", "move", "numbers", "octahedron", "page", "places", "polar", "row", "spot3", "square",
           "table", "three", "tint"]

if __name__ == "__main__":
    check()

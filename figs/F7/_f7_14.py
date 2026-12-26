"""Shared by the figures of F7, Chapter 14: molecules that change their places. The forms and the steps of phosphorus pentafluoride come from the
data folder F7/berry-map, and the levels of the curve with two valleys are computed here.

    five(c, (20, 15, 0.8, (3, 3)), 0.5)                    # PF5 on the way of Berry, halfway, with numbers on the atoms
    five(c, v, order=places_of("45-"), ring=(2,))          # a form by its name, with a ring round the third place
    wells()                                                # the levels and the waves of ammonia between its two valleys
"""

import csv
import math
from functools import cache
from pathlib import Path

import numpy as np
from _f7 import DASH, IMPROPER, INVERSION, MIRROR, RIGHT, SAME, TURN, WRONG, around, axis, group, mark, move, page, plane, row, tint  # noqa: F401
from _f7_01 import DARK, PAPER, SHADE, cross, hook, polar  # noqa: F401
from _f7_05 import spot3, square  # noqa: F401
from _f7_08 import counted, formula, ring  # noqa: F401
from _f7_groups import HEAD, ROWS  # noqa: F401

from chb.figlib import elements, models, molecules
from chb.figlib.tikz import text_size

DATA = Path(__file__).resolve().parents[2] / "data" / "F7"
ORANGE, BLUE, GREY, GREEN = "#F6C98A", "#A9C0F2", "#D8DDE4", "#A7D7C5"              # the balls: on the axis at the start, in the triangle, the pivot
RING, LONG = 1.534, 1.577                                                          # angstroms: a bond in the triangle and one on the axis
MINUS = "\N{MINUS SIGN}"


def read(folder, name):
    with open(DATA / folder / "extract" / f"{name}.csv", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def solid(record):
    """The places of the atoms of a record in structures/, as they stand there."""
    return np.array(models.mo.solid(molecules.structure(f"structures/{record}.yaml"))[1], float)


def berry(t):
    """The five places on the way of Berry, from t = 0 to t = 1: two on the axis, the pivot, two in the triangle. x points to the reader."""
    a, b = math.radians(90 - 30 * t), math.radians(60 + 30 * t)                     # half the angle of each pair
    p, q = LONG + (RING - LONG) * t, RING + (LONG - RING) * t
    return [(-p * math.cos(a), 0, p * math.sin(a)), (-p * math.cos(a), 0, -p * math.sin(a)), (RING, 0, 0),
            (-q * math.cos(b), q * math.sin(b), 0), (-q * math.cos(b), -q * math.sin(b), 0)]


def upright(p):
    """The same with the pivot at the top."""
    return [(-z, y, x) for x, y, z in p]


def name(form):
    """45- with a true minus."""
    return form.replace("-", MINUS)


def places_of(form):
    """Which atom stands on the axis above and below, and which three round it against the clock seen from above."""
    up, down = int(form[0]), int(form[1])
    rest = [k for k in range(1, 6) if k not in (up, down)]
    return (up, down, *(rest if form[2] == "+" else rest[::-1]))


def ball(c, at, r, fill, word="", size="small", color="ink", width=0.9):
    c.circle(at, r, n=48, fill=fill, color=color, width=width)
    if word:
        c.text(at, str(word), size=size)


def model(c, v, places, sticks, words=(), fills=(), r=0.27, center="", ringed=(), double=(), faint=(), more=(), size="small"):
    """Balls and sticks with their depth. center is the symbol of atom 0, and words and fills belong to all atoms."""
    at, parts = [spot3(p, v) for p in places], list(more)
    for i, j in sticks:                                                             # a stick ends at the edge of each ball
        a, b = np.array(places[i], float), np.array(places[j], float)
        cut = (b - a) * min(0.98 * r / v[2] / np.linalg.norm(b - a), 0.49)
        (p, z), (q, w) = spot3(a + cut, v), spot3(b - cut, v)
        look = {"color": "light" if (i, j) in faint else "ink", "width": 1.5}

        def stick(p=p, q=q, look=look, two=(i, j) in double):
            d = math.dist(p, q) or 1
            n = (0.06 * (p[1] - q[1]) / d, 0.06 * (q[0] - p[0]) / d) if two else (0, 0)
            for s in (1, -1) if two else (0,):
                c.segment((p[0] + s * n[0], p[1] + s * n[1]), (q[0] + s * n[0], q[1] + s * n[1]), **look)
        parts.append(((z + w) / 2 - 0.02, stick))
    shut = {i for i, (p, z) in enumerate(at) for q, w in at if w > z + 0.2 and math.dist(p, q) < 0.8 * r}         # behind another ball: no letter
    for i, (p, z) in enumerate(at):
        if i in shut:
            parts.append((z, lambda i=i, p=p: ball(c, p, r, fills[i] or "white")))
            continue
        if i == 0 and center:
            parts.append((z, lambda p=p: elements.atom(c, p, center, r)))
            continue
        parts.append((z, lambda i=i, p=p: ball(c, p, r, fills[i], words[i] if words else "", size)))
        if i in ringed:
            parts.append((z + 0.001, lambda p=p: c.circle(p, r + 0.09, color=RIGHT, width=1.8)))
    for _, draw in sorted(parts, key=lambda part: part[0]):
        draw()
    return [p for p, _ in at]


COLOURS = (ORANGE, ORANGE, GREY, BLUE, BLUE)


def five(c, v, t=0.0, order=(1, 2, 3, 4, 5), pivot=False, fills=COLOURS, r=0.27, places=None, size="small", ringed_at=None, **kw):
    """PF5. order has the numbers of the atoms on the axis above and below, of the pivot, and of the two others."""
    at = [(0, 0, 0), *(places or berry(t))]
    return model(c, v, at, [(0, k) for k in range(1, 6)], ("", *order), ("", *fills), r, "P", (3,) if pivot else (ringed_at,) if ringed_at else (), size=size, **kw)


FORMS = {f["form"]: f for f in read("berry-map", "forms")}
STEPS = {(s[a], int(s["stays"])): s[b] for s in read("berry-map", "steps") for a, b in (("from", "to"), ("to", "from"))}      # and the way back
FAR = {f: int(line["steps_from_12+"]) for f, line in FORMS.items()}
WALK = (("12+", 3), ("45-", 2), ("13-", 5), ("24+", 1), ("35-", 4), ("12-", None))   # one shortest way to the mirror image


def ammonia(h, length=1.012):
    """Nitrogen at the height h over the middle of three hydrogen atoms."""
    return [(0, 0, h), *ring(math.sqrt(length ** 2 - h ** 2), 0)]


NH = ((0, 1), (0, 2), (0, 3))
H_FILL = ("", "#FFFFFF", "#FFFFFF", "#FFFFFF")

HILL, OUT, MASS = 2023.0, 0.381, 2.487                                              # cm-1, angstroms, atomic mass units


@cache
def wells(n=801, wide=0.95):
    """The curve V0 ((x/x0)^2 - 1)^2 for ammonia with its lowest levels and waves, all in cm-1 and angstroms."""
    x = np.linspace(-wide, wide, n)
    d, v = x[1] - x[0], HILL * ((x / OUT) ** 2 - 1) ** 2
    k = 16.85763 / MASS / d ** 2                                                    # hbar^2/2m
    levels, waves = np.linalg.eigh(np.diag(v + 2 * k) - k * (np.eye(n, k=1) + np.eye(n, k=-1)))
    out = [w * np.sign(w[int(0.7 * n)]) / math.sqrt(d) for w in waves.T[:4]]
    return x, v, levels[:4], out


def cyclohexane(flipped=False):
    """The chair with its axis upright, as places for spot3: six carbon atoms, the six hydrogen atoms that are upright in the first chair, and the
    other six. The second chair is the mirror image, and the two hydrogen atoms of each carbon atom have changed their kind."""
    p = solid("cyclohexane")
    carbon, rest = p[:6], p[6:]
    up, out = [], []
    for k, q in enumerate(carbon):
        two = [h for h in rest if np.linalg.norm(h - q) < 1.3]
        assert len(two) == 2
        two.sort(key=lambda h, q=q: -abs(h[2] - q[2]))
        up.append(two[0])
        out.append(two[1])
        assert abs(two[0][2] - q[2]) > 1 and abs(two[1][2] - q[2]) < 0.6, k
    if not flipped:
        return [*carbon, *up, *out]
    turned = np.array([1, 1, -1])
    return [q * turned for q in (*carbon, *out, *up)]


CHAIR = [(k, (k + 1) % 6) for k in range(6)] + [(k, 6 + k) for k in range(6)] + [(k, 12 + k) for k in range(6)]


def chair(c, v, flipped=False, big=0.17, r=0.13, words=False):
    """Six of the twelve hydrogen atoms are dark, the same six in both chairs."""
    fills = ["#9CA3AF"] * 6 + ["#1F2937"] * 6 + ["#FFFFFF"] * 6
    at, parts = [spot3(p, v) for p in cyclohexane(flipped)], []
    for i, j in CHAIR:
        (p, z), (q, w) = at[i], at[j]
        parts.append(((z + w) / 2 - 0.02, lambda p=p, q=q, thick=2.4 if j < 6 else 1.3: c.segment(p, q, width=thick)))
    for i, (p, z) in enumerate(at):
        parts.append((z, lambda i=i, p=p: c.circle(p, big if i < 6 else r, n=36, fill=fills[i], color="ink", width=0.8)))
    for _, draw in sorted(parts, key=lambda part: part[0]):
        draw()
    return [p for p, _ in at]


# bullvalene: 0 the top, 1 to 3 below it, 4 to 6 the next, 7 to 9 the small ring
HEIGHTS = ((0.0, 2.969, 1), (1.4267, 2.4448, 3), (1.792, 1.1555, 3), (0.8833, 0.0, 3))
CAGE = [p for r, z, n in HEIGHTS for p in ([(0, 0, z)] if n == 1 else ring(r, z))]
BONDS = [(0, 1), (0, 2), (0, 3), (1, 4), (2, 5), (3, 6), (4, 7), (5, 8), (6, 9), (7, 8), (8, 9), (7, 9)]
DOUBLE = ((1, 4), (2, 5), (3, 6))


def cage_step(k=0):
    """The step that opens the bond of the small ring opposite to arm k. Gives for each place of the new shape the atom that comes to it, and
    the new places of the ten atoms, laid over the old ones as well as a turn can do it."""
    i, j = (n for n in range(3) if n != k)
    options = []
    for i, j in ((i, j), (j, i)):
        new = [7 + k, 7 + i, 7 + j, 4 + k, 4 + i, 4 + j, 1 + k, 1 + i, 1 + j, 0]
        old, there = np.array(CAGE, float)[new], np.array(CAGE, float)
        a, b = old.mean(0), there.mean(0)
        u, _, w = np.linalg.svd((there - b).T @ (old - a))
        d = np.sign(np.linalg.det(u @ w))
        turn = u @ np.diag([1, 1, d]) @ w
        now = (there - b) @ turn + a
        options.append((float(np.sqrt(((now - old) ** 2).sum(1).mean())), new, now))
    off, new, now = min(options, key=lambda o: o[0])
    out = [None] * 10
    for place, atom in enumerate(new):
        out[atom] = tuple(now[place])
    return off, new, out


def bonds_after(new):
    """The bonds and the double bonds of the atoms after the step."""
    key = lambda p: tuple(sorted((new[p[0]], new[p[1]])))  # noqa: E731
    return [key(b) for b in BONDS], [key(b) for b in DOUBLE]


def words(c, at, lines, size="small", color="ink", gap=0.45, pos="center"):
    """Some lines of words, one below the other, with the middle at `at`."""
    for k, line in enumerate(lines):
        c.text((at[0], at[1] + gap * ((len(lines) - 1) / 2 - k)), line, size=size, color=color, pos=pos)


def power(v):
    """1.5e-13 as a label."""
    e = math.floor(math.log10(v) + 1e-9)
    m = f"{v / 10 ** e:.2g}"
    return (m + r"\times" if m != "1" else "") + f"10^{{{e}}}"


def check():
    assert len(FORMS) == 20 and len(STEPS) == 60 and sorted(FAR.values()) == sorted([0, 5] + [1, 4] * 3 + [2, 3] * 6)
    for (form, pivot), to in zip(WALK, [f for f, _ in WALK[1:]], strict=False):
        assert STEPS[form, pivot] == to
    for (form, pivot), to in STEPS.items():                                         # the names agree with the shape that turns in space
        up, down, *three = places_of(form)
        while three[0] != pivot:
            three = [*three[1:], three[0]]
        p = dict(zip((up, down, *three), np.array(berry(1.0)), strict=True))
        a, b = sorted(three[1:])
        assert f"{a}{b}" == to[:2]
        axis = p[a] / np.linalg.norm(p[a])
        one, two, _ = (p[n] for n in range(1, 6) if n not in (a, b))
        assert (np.cross(one, two) @ axis > 0) == (to[2] == "+")
    angle = lambda p, q: math.degrees(math.acos(np.dot(p, q) / np.linalg.norm(p) / np.linalg.norm(q)))  # noqa: E731
    half = berry(0.5)
    assert abs(angle(half[0], half[1]) - 150) < 1e-6 and all(abs(angle(half[2], half[k]) - 105) < 1e-6 for k in (0, 1, 3, 4))
    _, _, e, _ = wells()
    assert np.allclose(e, (588.13, 589.49, 1597, 1666), atol=1.5), e
    off, new, now = cage_step()
    assert off < 0.6 and sorted(new) == list(range(10)), off
    long = [math.dist(now[a], now[b]) for a, b in bonds_after(new)[0]]
    assert 1.25 < min(long) and max(long) < 1.6
    assert text_size("12+")[0] > 0


check()

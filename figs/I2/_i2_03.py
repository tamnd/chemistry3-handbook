"""Shared by the figures of I2, Chapter 3: marks on the corners of a shape, a propeller seen along its axis, an ion in space from
data/I2/complex-distances and its mirror image, and a bottle with crystals.

    seen(c, (3, 3), 1.6, 60)                       # Λ: each blade goes 60 degrees against the clock, from the near atom to the far one
    seen(c, (8, 3), 1.6, -60)                      # Δ
    atoms, sticks = ion("2200710", mirror=True)    # for space(): the axis of the blades looks at the reader

The places of an octahedron have the numbers of _i2_complex.py. Run the file to check the hands and the counts.
"""

import csv
import math
from pathlib import Path

from _i2_01 import crystals
from _i2_02 import BACK, FILL, HUE, INK, METAL, STRUT, along, arc_arrow, atom, bond, cross, f, hook, metal, number, page, pair, panel, space, tex, tint, turned
from _i2_complex import ACROSS, ball, bridge, centre, hexagon, octahedron, plain, prism, square, tetrahedron, wedge

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/I2/complex-distances/extract"
FORMS = ROOT / "data/I2/isomer-counts/extract"
GREEN, VIOLET, YELLOW, RED = "#3E9B5C", "#7E57C2", "#EAA915", "#D2553F"       # colours of salts, after the words of the sources
ELEMENT = {**HUE, "Co": METAL}
LEFT, RIGHTHAND = "#1D4ED8", "#B45309"                                         # the blades of Λ and of Δ; the letter says it too
KIND = {"A": ("white", "#64748B"), "B": ("#F59E0B", "#92400E"), "C": ("#4C1D95", "#4C1D95")}
CUBE = [(0, 1, 0), (0, -1, 0), (-1, 0, 1), (1, 0, 1), (1, 0, -1), (-1, 0, -1)]              # the six places in space: right, up, near
CUBE = [(x / math.sqrt(x * x + z * z) if x else 0.0, float(y), z / math.sqrt(x * x + z * z) if z else 0.0) for x, y, z in CUBE]
SMALL = [(0.0, 1.0), (0.0, -1.0), (-0.9, -0.44), (0.9, -0.44), (0.9, 0.44), (-0.9, 0.44)]


def forms(formula, shape):
    """[(places, drawings, has a mirror twin)] and (forms, forms with mirror images as one) from the data set."""
    with open(FORMS / "forms.csv", encoding="utf-8") as file:
        out = [(r["places"], int(r["arrangements"]), r["has_a_mirror_twin"] == "yes") for r in csv.DictReader(file)
               if (r["complex"], r["shape"]) == (formula, shape)]
    with open(FORMS / "counts.csv", encoding="utf-8") as file:
        n = next((int(r["forms"]), int(r["forms_when_mirror_images_are_one"])) for r in csv.DictReader(file)
                 if (r["complex"], r["shape"]) == (formula, shape))
    return out, n


def mini(c, x, y, marks, s=0.62, r=0.16, words=False):
    """A small octahedron with marked corners: A is an open ball, B a light full one and C a dark one. words writes the letters too."""
    at = [(x + s * u, y + s * v) for u, v in SMALL]
    for i in range(6):
        for j in range(i + 1, 6):
            if ACROSS[i] != j:
                c.segment(at[i], at[j], color="light", width=0.8)
    for k in (4, 5, 0, 1, 2, 3):
        c.segment((x, y), at[k], color="#94A3B8" if k in (4, 5) else "ink", width=0.9 if k in (4, 5) else 1.5 if k in (2, 3) else 1.2)
    c.circle((x, y), 0.6 * r, fill="#CBD5E1", color="#475569", width=0.8)
    for k in (4, 5, 0, 1, 2, 3):
        fill, line = KIND[marks[k]]
        c.circle(at[k], r, fill=fill, color=line, width=1.0)
        if words:
            c.label(at[k], rf"\mathrm{{{marks[k]}}}", pos="center", size="footnotesize", tick=True, gap=0, color="white" if marks[k] == "C" else "ink")
    return at


def bow(c, p, q, about, out=0.45, colour=LEFT, width=2.4, dash="solid", fade=False, a=0.0, b=0.0):
    """A blade from p to q as a bow on the side away from about. With fade its second half is pale. a and b stay free at the ends."""
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    d = math.dist(m, about)
    u = ((m[0] - about[0]) / d, (m[1] - about[1]) / d) if d > 0.05 else (0.0, 1.0)
    top = (m[0] + 2 * out * u[0], m[1] + 2 * out * u[1])
    pts = [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * top[0] + t * t * q[0], (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * top[1] + t * t * q[1])
           for t in (k / 40 for k in range(41))]
    pts = [z for z in pts if math.dist(z, p) >= a and math.dist(z, q) >= b]
    if fade:
        n = len(pts) // 2
        c.path(pts[n:], color=tint(colour, 0.55), width=width, dash=dash)
        c.path(pts[:n + 1], color=colour, width=width, dash=dash)
    else:
        c.path(pts, color=colour, width=width, dash=dash)
    return pts


def polar(o, r, a):
    return o[0] + r * math.cos(math.radians(a)), o[1] + r * math.sin(math.radians(a))


def sweep(c, o, r, a0, a1, colour="ink", width=1.2):
    """A bow about o from a0 to a1 degrees with a head at its end."""
    c.path([polar(o, r, a0 + (a1 - a0) * k / 24) for k in range(25)], color=colour, width=width, arrow="->")


def seen(c, o, radius, turn, start=90, blades=3, colour=None, r=0.27, words="N", far=1.0, metal_word="Co", other=("Cl", "#15803D"), out=0.42):
    """A propeller seen along the axis of its blades. Three atoms are near, at start, start + 120 and start + 240 degrees. The far ones are
    turned by turn degrees: a positive turn goes against the clock and is Λ. With two blades the last two places hold another ligand."""
    colour = colour or (LEFT if turn > 0 else RIGHTHAND if turn < 0 else "#475569")
    near = [polar(o, radius, start + 120 * k) for k in range(3)]
    back = [polar(o, far * radius, start + 120 * k + turn) for k in range(3)]
    for k, p in enumerate(back):
        bond(c, o, p, 0.2, r, width=1.0, colour="#94A3B8")
        hue = colour if k < blades else other[1]
        c.circle(p, 0.92 * r, fill=tint(hue, 0.86), color=tint(hue, 0.35), width=0.9)
        w = words if k < blades else other[0]
        if w:
            c.label(p, tex(w), pos="center", size="footnotesize", tick=True, gap=0, color="mutedtext")
    for k in range(blades):
        bow(c, near[k], back[k], o, out=out, colour=colour, fade=True, a=r, b=0.92 * r)
    for k, p in enumerate(near):
        bond(c, o, p, 0.2, r, width=2.2)
        hue = colour if k < blades else other[1]
        c.circle(p, r, fill=tint(hue, 0.5), color=hue, width=1.3)
        w = words if k < blades else other[0]
        if w:
            c.label(p, tex(w), pos="center", size="footnotesize", tick=True, gap=0)
    metal(c, o, metal_word, r=0.3)
    return near, back


def clay(c, o, reach, turn, start=90, blades=3, ball_colour="#D97706"):
    """The model of the lab, seen along a face: arms with a pen mark at 5/7 of the way to the small ball, and blades of wire between the marks."""
    colour, wood = LEFT if turn > 0 else RIGHTHAND, "#A16207"
    near, far = ([start + 120 * k + t for k in range(3)] for t in (0, turn))
    for a in far:
        c.segment(o, polar(o, reach, a), color=tint(wood, 0.55), width=2.2)
        c.circle(polar(o, reach, a), 0.19, fill=tint(ball_colour, 0.8), color=tint(ball_colour, 0.4), width=0.9)
    for k in range(blades):
        bow(c, polar(o, reach * 5 / 7, near[k]), polar(o, reach * 5 / 7, far[k]), o, out=0.3 * reach / 2, colour=colour, fade=True, width=2.8)
    for a in near:
        c.segment(o, polar(o, reach, a), color=wood, width=2.8)
        c.circle(polar(o, reach, a), 0.22, fill=tint(ball_colour, 0.4), color=ball_colour, width=1.1)
    for a, pale in [(a, True) for a in far] + [(a, False) for a in near]:
        c.circle(polar(o, reach * 5 / 7, a), 0.06, fill=tint(INK, 0.55) if pale else INK, color=None)
    c.circle(o, 0.215 * reach, fill="#CBD5E1", color="#475569", width=1.2)


def rows(record):
    """[(element, atom, part, (x, y, z) in pm)] of a record, each atom of the list once for each place."""
    with open(DATA / "places.csv", encoding="utf-8") as file:
        return [(r["element"], r["atom"], r["part"], (float(r["x_pm"]), float(r["y_pm"]), float(r["z_pm"])))
                for r in csv.DictReader(file) if r["record"] == str(record)]


def _dot(p, q):
    return sum(a * b for a, b in zip(p, q, strict=True))


def _times(p, q):
    return p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0]


def _one(p):
    s = math.sqrt(_dot(p, p))
    return tuple(a / s for a in p)


def looking(points, pairs):
    """The three directions right, up and near, so that the axis of three blades looks at the reader. pairs are the donor atoms of each blade."""
    best = None
    for k in range(4):
        three = [pairs[0][0], pairs[1][k & 1], pairs[2][k >> 1]]
        s = tuple(sum(points[i][j] for i in three) for j in range(3))
        if best is None or _dot(s, s) > best[0]:
            best = (_dot(s, s), s, three)
    _, s, three = best
    near = _one(s)
    first = points[three[0]]
    up = _one(tuple(a - _dot(first, near) * b for a, b in zip(first, near, strict=True)))
    return (_times(up, near), up, near), three


def ion(record, mirror=False):
    """(atoms, sticks, turn): the ion with its axis toward the reader, for space(). turn is the mean turn of the far triangle against the near
    one in degrees, positive against the clock. mirror changes left and right."""
    seen_names, data = set(), []
    for element, name, part, p in rows(record):
        if (name, p) not in seen_names and not (element == "Co" and name in {n for n, _ in seen_names}):
            seen_names.add((name, p))
            data.append((element, name, part, p))
    points = [p for *_, p in data]
    if str(record) == "2200710":
        pairs = [[i for i, (e, _, part, _) in enumerate(data) if e == "N" and part == f"en {k}"] for k in (1, 2, 3)]
        ring = [(i, j) for i, (e, _, a, p) in enumerate(data) for j, (g, _, b, q) in enumerate(data)
                if i < j and a == b and e + g in ("NC", "CN", "CC") and math.dist(p, q) < 170]
        middle = [i for i, d in enumerate(data) if d[0] == "Co"]
    else:
        cobalt = [i for i, d in enumerate(data) if d[0] == "Co"]
        middle = [i for i in cobalt if math.dist(points[i], (0, 0, 0)) < 1]
        pairs = [[i for i, d in enumerate(data) if d[0] == "O" and math.dist(points[i], points[k]) < 215] for k in cobalt if k not in middle]
        ring = [(k, i) for k in cobalt if k not in middle for i, d in enumerate(data) if d[0] in "ON" and math.dist(points[i], points[k]) < 215]
    ((right, up, near), three) = looking(points, pairs)
    flip = -1 if mirror else 1
    view = [(flip * _dot(p, right), _dot(p, up), _dot(p, near)) for p in points]
    turns = []
    for pair in pairs:
        a = next(i for i in pair if i in three)
        b = next(i for i in pair if i != a)
        t = math.degrees(math.atan2(view[b][1], view[b][0]) - math.atan2(view[a][1], view[a][0]))
        turns.append((t + 180) % 360 - 180)
    sticks = [(middle[0], i) for pair in pairs for i in pair] + ring
    return [(e, n, v) for (e, n, _, _), v in zip(data, view, strict=True)], sticks, sum(turns) / 3


def hand(pairs):
    """The hand of two or three blades that lie on edges of the octahedron, from the numbers of their ends: Λ or Δ."""
    signs = set()
    for k in range(len(pairs)):
        for m in range(k):
            (a, b), (d, e) = ([CUBE[i] for i in pairs[z]] for z in (k, m))
            u, v = ([y - x for x, y in zip(p, q, strict=True)] for p, q in ((a, b), (d, e)))
            w = [y - x for x, y in zip(a, d, strict=True)]
            s = _dot(_times(u, v), w) * _dot(u, v)
            signs.add((s > 1e-9) - (s < -1e-9))
    signs.discard(0)
    return {frozenset({1}): "Λ", frozenset({-1}): "Δ"}.get(frozenset(signs), "none")


def bottle(c, x, floor, colour, seed=1, r=0.62, high=3.1, n=22, words=""):
    """A sealed tube with crystals, and a paper with words. Without a colour it is an empty place: a broken outline and a question mark."""
    top = floor + high
    line = [(x - r, floor + 0.25), (x - r, top - 0.5), (x - 0.12, top - 0.1), (x - 0.1, top + 0.2), (x + 0.1, top + 0.2), (x + 0.12, top - 0.1),
            (x + r, top - 0.5), (x + r, floor + 0.25), (x + r - 0.2, floor + 0.03), (x - r + 0.2, floor + 0.03)]
    if colour is None:
        c.path(line, color="#94A3B8", width=1.2, closed=True, dash="dashed")
        c.text((x, floor + 0.45 * high), r"\strut\textbf{?}", gap=0, color="mutedtext")
        return
    c.path(line, fill="#F8FAFC", color="#475569", width=1.3, closed=True)
    crystals(c, x - r + 0.07, x + r - 0.07, floor + 0.07, n, colour, seed=seed, s=0.2, slope=0)
    if words:
        c.text((x, floor + 0.68 * high), STRUT + words, gap=0, size="footnotesize")


def shelf(c, x0, x1, y, h=0.22):
    c.polygon([(x0, y), (x1, y), (x1, y - h), (x0, y - h)], fill=tint("#8B5E34", 0.4), color="#6B3F12", width=1.0)


def green(c, x, y, s=1.0, r=0.3, hue=("N", "Cl"), words=True):
    """trans-[CoCl2(en)2]+: the chlorides above and below."""
    n, x2 = hue
    at = octahedron(c, x, y, "Co", [x2, x2, n, n, n, n], s=s, r=r, m=0.28, words=words)
    for p, q in ((2, 3), (4, 5)):
        bow(c, at[p], at[q], (x, y), out=0.32 * s, a=r, b=r, width=1.8)
    return at


def violet(c, x, y, s=1.0, r=0.3, flip=False, colour=LEFT):
    """cis-[CoCl2(en)2]+: one chloride above, one in front on the right, or on the left with flip. Gives its hand."""
    one = {0: 0, 1: 1, 2: 3, 3: 2, 4: 5, 5: 4} if flip else {k: k for k in range(6)}
    words = [None] * 6
    for k, w in enumerate(["Cl", "N", "N", "Cl", "N", "N"]):
        words[one[k]] = w
    at = octahedron(c, x, y, "Co", words, s=s, r=r, m=0.28)
    pairs = [(one[1], one[2]), (one[4], one[5])]
    for p, q in pairs:
        bow(c, at[p], at[q], (x, y), out=0.32 * s, a=r, b=r, width=1.8, colour=colour)
    return hand(pairs)


def check():
    for i, j in ACROSS.items():
        assert math.dist(CUBE[i], CUBE[j]) > 1.99
    # Λ of the definition: three near corners, each blade 60 degrees against the clock. The face above, front left, front right looks at the reader
    points = CUBE
    near = _one(tuple(sum(points[i][k] for i in (0, 2, 3)) for k in range(3)))
    up = _one(tuple(a - _dot((0, 1, 0), near) * b for a, b in zip((0, 1, 0), near, strict=True)))
    right = _times(up, near)
    angle = [math.degrees(math.atan2(_dot(p, up), _dot(p, right))) % 360 for p in points]
    against = [(i, next(j for j in (1, 4, 5) if abs((angle[j] - angle[i]) % 360 - 60) < 0.01)) for i in (0, 2, 3)]
    with_clock = [(i, next(j for j in (1, 4, 5) if abs((angle[i] - angle[j]) % 360 - 60) < 0.01)) for i in (0, 2, 3)]
    assert hand(against) == "Λ" and hand(with_clock) == "Δ", (against, hand(against))
    assert hand([(2, 3), (4, 5)]) == "none"
    for record, want in (("2200710", 53.6), ("1525674", 54.7)):
        assert abs(ion(record)[2] - want) < 0.15 and abs(ion(record, True)[2] + want) < 0.15, ion(record)[2]
    assert forms("MA4B2", "octahedron")[1] == (2, 2) and [n for _, n, _ in forms("MA2B2C2", "octahedron")[0]] == [24, 24, 12, 12, 12, 6]
    print("Chapter 3 of I2: checked")


__all__ = ["ACROSS", "BACK", "CUBE", "ELEMENT", "FILL", "GREEN", "INK", "KIND", "LEFT", "RED", "RIGHTHAND", "STRUT", "VIOLET", "YELLOW", "along", "arc_arrow", "atom",
           "ball", "bond", "bottle", "bow", "bridge", "centre", "check", "clay", "cross", "f", "forms", "green", "hand", "hexagon", "hook", "ion", "metal",
           "mini", "number", "octahedron", "page", "pair", "panel", "plain", "polar", "prism", "rows", "seen", "shelf", "space", "square", "sweep", "tetrahedron",
           "tex", "tint", "turned", "violet", "wedge"]

if __name__ == "__main__":
    check()

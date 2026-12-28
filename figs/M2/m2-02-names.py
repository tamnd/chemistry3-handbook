"""M2, Chapter 2: the figures of names and numbers. Tables, the counts of the groups, the strip that becomes a stair, and the summary."""

import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _m2_02 import (
    AXIS,
    FIRST,
    GREY,
    LIGHT,
    PLANE,
    SECOND,
    Cell,
    Space,
    atoms,
    bonds,
    cross,
    hook,
    molecule,
    page,
    rows,
    sign,
    words,
)
from chb.figlib import FULL, figure, tint
from chb.figlib.table import Table

GOOD = tint(FIRST, 0.72)


@figure("m2-02-why-not-28", size=(FULL, 3.3), kind="drawing",
        alt="A table with seven rows for the boxes and four columns P, C, I and F. Fourteen fields are filled. Triclinic P. Monoclinic P and C. "
            "Orthorhombic all four. Tetragonal P and I. Cubic P, I and F. Hexagonal P. Rhombohedral, one, with the letter R. Nine fields name a "
            "lattice that is in the table already, and five have a cross.")
def fields(c):
    page(c, FULL, 3.3)
    table = [("triclinic", "P", "=P", "=P", "=P"), ("monoclinic", "P", "C", "=C", "=C"), ("orthorhombic", "P", "C", "I", "F"),
             ("tetragonal", "P", "=P", "I", "=I"), ("cubic", "P", "x", "I", "F"), ("hexagonal", "P", "x", "x", "x"), ("rhombohedral", "R", "x", "=R", "=R")]
    flat = [f for row in table for f in row[1:]]
    assert (sum(len(f) == 1 and f != "x" for f in flat), sum(f.startswith("=") for f in flat), flat.count("x")) == (14, 9, 5)
    x0, y0, w, h = 3.9, 7.35, 1.75, 0.86
    for j, (t, what) in enumerate((("P", "corners"), ("C", "+ floor, lid"), ("I", "+ centre"), ("F", "+ all faces"))):
        c.label((x0 + w * (j + 0.5), y0 + 0.62), t, pos="center")
        words(c, x0 + w * (j + 0.5), y0 + 0.24, what, colour="mutedtext", size="small")
    for i, row in enumerate(table):
        y = y0 - h * (i + 0.5)
        words(c, x0 - 0.25, y, row[0], pos="left", gap=0)
        count = sum(len(f) == 1 and f != "x" for f in row[1:])
        words(c, x0 + 4 * w + 0.75, y, str(count))
        for j, f in enumerate(row[1:]):
            x = x0 + w * (j + 0.5)
            full = len(f) == 1 and f != "x"
            c.rounded_rect(x - w / 2 + 0.06, y - h / 2 + 0.06, x + w / 2 - 0.06, y + h / 2 - 0.06, 0.08, fill=GOOD if full else "#FFFFFF", color=FIRST if full else LIGHT, width=0.9)
            if f == "x":
                cross(c, x, y, 0.13)
            else:
                c.label((x, y), f.replace("=", r"=\,"), pos="center", color="ink" if full else GREY)
    c.segment((x0 + 4 * w + 0.4, y0 - 7 * h - 0.04), (x0 + 4 * w + 1.1, y0 - 7 * h - 0.04), color="ink", width=0.7)
    words(c, x0 + 4 * w + 0.75, y0 - 7 * h - 0.35, "14")


@figure("m2-02-check-place-the-crystal", size=(FULL, 1.75), kind="drawing",
        alt="A table with four crystals. A: three equal edges, three right angles, one direction of order 2. B: two equal edges, an angle of 120 "
            "degrees, one screw axis 3 1. C: two equal edges, right angles, one screw axis 4 2. D: three different edges, right angles, three screw axes 2 1.")
def place(c):
    page(c, FULL, 1.75)
    data = [(r"\strut A", "$a=b=c$", "all 90°", r"one direction of order 2"), (r"\strut B", "$a=b$", r"$\gamma=120^\circ$, the others 90°", r"one axis $3_1$"),
            (r"\strut C", "$a=b$", "all 90°", r"one axis $4_2$"), (r"\strut D", "all different", "all 90°", r"three axes $2_1$ at right angles")]
    t = Table(c, data, head=["", r"\strut edges", r"\strut angles", r"\strut axes"], widths=[0.9, 2.9, 4.4, 4.8], height=0.78, at=(0.2, 3.95), align="left")
    t.tint(col=0)


@figure("m2-02-check-follow-the-atom", size=(FULL, 2.3), kind="crystal",
        alt="One cell twice. Along b, with a to the right and c up: A near the lower left corner, Q at the left above the middle, P and R at the same "
            "place near the upper right corner. Along a, with b to the right and c up: A low, P high, R high and a little more to the right, Q above the middle.")
def follow(c):
    page(c, FULL, 2.3)
    at = {"A": (0.15, 0.20, 0.10), "P": (0.85, 0.70, 0.90), "Q": (0.15, 0.80, 0.60), "R": (0.85, 0.80, 0.90)}
    for x0, i, name, edge in ((1.4, 0, "along $b$", "a"), (8.0, 1, "along $a$", "b")):
        y0, w, h = 1.15, 4.2, 4.2
        for u in (0.25, 0.5, 0.75):
            c.segment((x0 + w * u, y0), (x0 + w * u, y0 + h), color=LIGHT, width=0.5)
            c.segment((x0, y0 + h * u), (x0 + w, y0 + h * u), color=LIGHT, width=0.5)
        c.path([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], closed=True, color="ink", width=1.1)
        c.label((x0 + w + 0.25, y0), edge, pos="center")
        c.label((x0, y0 + h + 0.25), "c", pos="center")
        seen = {}
        for k, p in at.items():
            seen.setdefault((p[i], p[2]), []).append(k)
        for (u, v), ks in seen.items():
            x, y = x0 + w * u, y0 + h * v
            c.circle((x, y), 0.17, fill=FIRST if ks == ["A"] else SECOND, color="ink", width=0.7)
            left = "P" in ks
            words(c, x - 0.27 if left else x + 0.27, y, ", ".join(ks), pos="left" if left else "right", gap=0)
        words(c, x0 + w / 2, 0.5, name)


@figure("m2-02-symbol-as-a-sentence", size=(FULL, 3.0), kind="drawing",
        alt="The symbol P 2 1 / c in large letters. Lines lead from the P to the words corners only, from 2 1 to a screw along b, and from the c to a "
            "glide plane across b with the push along c. Below stand the four moves.")
def sentence(c):
    page(c, FULL, 3.0)
    y = 6.6
    for x, t, colour in ((3.4, "P", FIRST), (6.35, "2_1", AXIS), (7.55, "/", "ink"), (9.3, "c", PLANE)):
        c.label((x, y), t, pos="center", color=colour, size="huge")
    for x, u, lines, colour in ((3.4, 2.2, ["the lattice:", "corners only"], FIRST), (6.35, 6.35, ["along $b$:", "half a turn, half an edge"], AXIS), (9.3, 11.1, ["across $b$:", "a glide with push $c/2$"], PLANE)):
        c.path([(x, y - 0.55), (x, y - 0.85), (u, y - 0.85), (u, y - 1.15)], color=colour, width=0.9)
        words(c, u, y - 1.62, lines, colour=colour, line=0.45)
    c.segment((0.4, 4.1), (13.0, 4.1), color=LIGHT, width=0.7)
    for k, (m, what) in enumerate(((r"x,\ y,\ z", "nothing"), (r"-x,\ y+\tfrac12,\ -z+\tfrac12", "the screw"), (r"-x,\ -y,\ -z", "an inversion"), (r"x,\ -y+\tfrac12,\ z+\tfrac12", "the glide"))):
        c.label((1.9, 3.5 - 0.88 * k), str(k + 1), pos="center", color=GREY)
        c.label((2.7, 3.5 - 0.88 * k), m, pos="right", gap=0)
        words(c, 8.3, 3.5 - 0.88 * k, what, pos="right", gap=0)


@figure("m2-02-places-in-the-symbol", size=(FULL, 2.6), kind="drawing",
        alt="A table. Triclinic: no direction. Monoclinic: b. Orthorhombic: a, b, c. Tetragonal: c, then a and b, then the diagonals of the floor. "
            "Trigonal and hexagonal: c, then a and b, then the directions between them. Cubic: the edges, the diagonals of the cube with a 3, the diagonals of the faces.")
def places(c):
    page(c, FULL, 2.6)
    data = [(r"\strut triclinic", "none", "", ""), (r"\strut monoclinic", "$b$", "", ""), (r"\strut orthorhombic", "$a$", "$b$", "$c$"),
            (r"\strut tetragonal", "$c$", "$a$ and $b$", "diagonals of the floor"), (r"\strut trigonal, hexagonal", "$c$", "$a$ and $b$", "between $a$ and $b$"),
            (r"\strut cubic", "the edges", "cube diagonals: 3", "diagonals of the faces")]
    t = Table(c, data, head=["", r"\strut first place", r"\strut second place", r"\strut third place"], widths=[3.5, 2.5, 3.3, 3.7], height=0.8, at=(0.2, 6.05), align="left")
    t.tint(row=5, col=2, color=SECOND)


SYSTEMS = [("triclinic", 2, 1), ("monoclinic", 13, 3), ("orthorhombic", 59, 9), ("tetragonal", 68, 16), ("trigonal", 25, 11), ("hexagonal", 27, 12), ("cubic", 36, 13)]


@figure("m2-02-map-of-230", size=(FULL, 2.7), kind="graph",
        alt="Bars for the seven systems. Triclinic 2 groups, monoclinic 13, orthorhombic 59, tetragonal 68, trigonal 25, hexagonal 27, cubic 36. A "
            "dark part shows the groups that keep the hand: 1, 3, 9, 16, 11, 12 and 13.")
def count(c):
    page(c, FULL, 2.7)
    assert sum(a for _, a, _ in SYSTEMS) == 230 and sum(b for _, _, b in SYSTEMS) == 65
    x0, k = 3.2, 0.125
    for i, (name, both, dark) in enumerate(SYSTEMS):
        y = 6.35 - 0.78 * i
        words(c, x0 - 0.2, y, name, pos="left", gap=0)
        c.path([(x0, y - 0.25), (x0 + k * both, y - 0.25), (x0 + k * both, y + 0.25), (x0, y + 0.25)], closed=True, fill=tint(FIRST, 0.7), color=None)
        c.path([(x0, y - 0.25), (x0 + k * dark, y - 0.25), (x0 + k * dark, y + 0.25), (x0, y + 0.25)], closed=True, fill=FIRST, color=None)
        words(c, x0 + k * both + 0.15, y, str(both), pos="right", gap=0)
        if dark > 5:
            words(c, x0 + k * dark - 0.1, y, str(dark), pos="left", gap=0, colour="#FFFFFF")
    c.segment((x0, 1.3), (x0, 6.75), color="ink", width=0.8)
    for x, colour, t in ((3.2, FIRST, "keep the hand: 65"), (8.0, tint(FIRST, 0.7), "change the hand: 165")):
        c.path([(x - 0.05, 0.35), (x + 0.25, 0.35), (x + 0.25, 0.65), (x - 0.05, 0.65)], closed=True, fill=colour, color=None)
        words(c, x + 0.4, 0.5, t, pos="right", gap=0)


ALL = 535110                                                 # entries in the whole database on 28 December 2026, from the same page as groups.csv


@figure("m2-02-most-used-groups", size=(FULL, 2.9), kind="graph",
        alt="Bars with the share of all entries in percent. P 2 1 / c 30.1, P -1 23.0, C 2/c 7.9, P 2 1 2 1 2 1 5.2, P 2 1 4.0, P b c a 2.8, P n m a 1.8, "
            "P n a 2 1 1.3, and the group of salt, F m -3 m, 0.9.")
def used(c):
    page(c, FULL, 2.9)
    names = {"P21/c": r"P2_1/c", "P-1": r"P\bar 1", "C2/c": r"C2/c", "P212121": r"P2_12_12_1", "P21": r"P2_1", "Pbca": r"Pbca", "Pnma": r"Pnma", "Pna21": r"Pna2_1", "Fm-3m": r"Fm\bar 3m"}
    share = {g: 100 * sum(int(r["entries"]) for r in rows("groups") if r["group"] == g) / ALL for g in names}
    assert round(share["P21/c"], 1) == 30.1 and round(share["Fm-3m"], 1) == 0.9 and 60.5 < sum(list(share.values())[:3]) < 61.5
    x0, k = 2.6, 0.31
    for i, (g, t) in enumerate(names.items()):
        y = 6.85 - 0.72 * i
        c.label((x0 - 0.2, y), t, pos="left", gap=0)
        c.path([(x0, y - 0.24), (x0 + k * share[g], y - 0.24), (x0 + k * share[g], y + 0.24), (x0, y + 0.24)], closed=True, fill=SECOND if g == "Fm-3m" else FIRST, color=None)
        words(c, x0 + k * share[g] + 0.15, y, f"{share[g]:.1f} " + r"\%" + ("   salt" if g == "Fm-3m" else ""), pos="right", gap=0)
    c.segment((x0, 0.7), (x0, 7.2), color="ink", width=0.8)
    words(c, 12.9, 0.75, "share of all entries", pos="left", colour="mutedtext", gap=0)


@figure("m2-02-check-read-three", size=(FULL, 2.4), kind="drawing",
        alt="Left three cards with the symbols F d -3 m, P 4 1 2 1 2 and C 2/m. Right six sentences with the letters a to f.")
def read(c):
    page(c, FULL, 2.4)
    for k, t in enumerate((r"Fd\bar 3m", r"P4_12_12", r"C2/m")):
        y = 4.95 - 1.85 * k
        c.rounded_rect(0.3, y - 0.62, 3.6, y + 0.62, 0.12, color=FIRST, width=1.1, fill=tint(FIRST, 0.9))
        c.label((1.95, y), t, pos="center", size="large")
    lines = ("Two opposite faces have a point in the middle.", "A quarter turn climbs a quarter of the edge.", "The crystal is cubic.",
             "A mirror stands across the one special direction.", "The first place is a glide with a quarter push.", "All molecules may have the same hand.")
    for k, t in enumerate(lines):
        y = 5.4 - 0.93 * k
        words(c, 4.8, y, "abcdef"[k], colour=AXIS)
        words(c, 5.25, y, t, pos="right", gap=0)


@figure("m2-02-lab-fold-a-screw", size=(FULL, 3.4), kind="drawing",
        alt="Strip B and strip C, each as a flat field of squares 12 wide and 24 high with thick marks, and beside it the same strip as an upright tube. "
            "On B the marks climb to the right, and on C to the left.")
def lab(c):
    page(c, FULL, 3.4)
    a, y0 = 0.265, 1.35
    for x0, name, marks, turn in ((0.65, "B", ((0, 0), (4, 4), (8, 8)), 1), (7.4, "C", ((0, 0), (4, 8), (8, 4)), -1)):
        for k in range(13):
            c.segment((x0 + a * k, y0), (x0 + a * k, y0 + 24 * a), color=GREY if k % 12 == 0 else LIGHT, width=0.9 if k % 12 == 0 else 0.4)
        for k in range(25):
            c.segment((x0, y0 + a * k), (x0 + 12 * a, y0 + a * k), color=GREY if k % 12 == 0 else LIGHT, width=0.9 if k % 12 == 0 else 0.4)
        c.path([(x0 + 12 * a, y0), (x0 + 13 * a, y0), (x0 + 13 * a, y0 + 24 * a), (x0 + 12 * a, y0 + 24 * a)], color=GREY, width=0.8, dash="dashed")
        points = [(u, v + 12 * r) for u, v in marks for r in (0, 1)] + [(0, 24)]
        assert len(points) == 7 and (4, 4 if turn > 0 else 8) in points
        for u, v in points:
            c.circle((x0 + a * u, y0 + a * v), 0.115, fill=AXIS, color=None)
            if u == 0:
                c.circle((x0 + a * 12, y0 + a * v), 0.115, fill=tint(AXIS, 0.6), color=None)
        for r in (0, 1):
            way = [(0, 0), (12, 12)] if turn > 0 else [(12, 0), (0, 12)]
            c.segment(*[(x0 + a * u, y0 + a * (v + 12 * r)) for u, v in way], color=AXIS, width=0.8, dash="dashed")
        for u in (0, 4, 8, 12):
            words(c, x0 + a * u, y0 - 0.28, str(u), colour="mutedtext", size="small")
        for v in (0, 12, 24):
            words(c, x0 - 0.12, y0 + a * v, str(v), pos="left", gap=0, colour="mutedtext", size="small")
        c.path([(x0 + 13 * a + 0.25, y0 + 12 * a), (x0 + 13 * a + 0.8, y0 + 12 * a)], color="ink", width=1.1, arrow="->")
        # the tube: 12 squares round, so the radius is 12/(2 pi) squares; column 0 stands in front
        R, X, flat = 12 * a / (2 * math.pi), x0 + 13 * a + 1.65, 0.22
        def on(u, v, R=R, X=X, flat=flat):
            w = math.radians(-90 + 30 * u)
            return (X + R * math.cos(w), y0 + a * v + flat * R * math.sin(w) + flat * R), math.sin(w) <= 1e-9
        c.path([(X - R, y0 + flat * R)] + [on(u, 0)[0] for u in np.linspace(-3, 3, 25)] + [(X + R, y0 + flat * R), (X + R, y0 + 24 * a + flat * R)] + [on(u, 24)[0] for u in np.linspace(3, 9, 25)], closed=True, fill="#FBF8F1", color=None)
        for u in range(-3, 4):
            c.segment(on(u, 0)[0], on(u, 24)[0], color=LIGHT, width=0.4)
        for v in range(25):
            c.path([on(u, v)[0] for u in np.linspace(-3, 3, 25)], color=GREY if v % 12 == 0 else LIGHT, width=0.7 if v % 12 == 0 else 0.4)
        c.path([on(u, 24)[0] for u in np.linspace(0, 12, 60)], color=GREY, width=0.8)
        for s in (-1, 1):
            c.segment((X + s * R, y0 + flat * R), (X + s * R, y0 + 24 * a + flat * R), color=GREY, width=0.8)
        for q in np.arange(0, 24, 0.25):
            (p, f), (r, g) = on(turn * q, q), on(turn * (q + 0.25), q + 0.25)
            c.segment(p, r, color=AXIS if f and g else tint(AXIS, 0.65), width=0.9 if f and g else 0.6)
        for u, v in points:
            p, front = on(u, v)
            c.circle(p, 0.115, fill=AXIS if front else tint(AXIS, 0.6), color=None)
        words(c, x0 + 6 * a, 0.45, f"strip {name}")
        c.label((X, 0.45), "3_1" if turn > 0 else "3_2", pos="center", color=AXIS)


def box(c, x, y, a=0.75, colour="ink", fill=None):
    """A small cube with its lower left front corner at (x, y)."""
    d, e = 0.42 * a, 0.3 * a
    c.path([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], closed=True, color=colour, width=1.0, fill=fill)
    c.path([(x, y + a), (x + d, y + a + e), (x + a + d, y + a + e), (x + a + d, y + e), (x + a, y)], color=colour, width=1.0)
    c.segment((x + a, y + a), (x + a + d, y + a + e), color=colour, width=1.0)


@figure("m2-02-error-shape-is-symmetry", size=(FULL, 2.2), kind="drawing",
        alt="Two rows. The upper row, with a cross, goes from the look of the box to the name of the system. The lower row, with a tick, goes from the "
            "moves that work to the system and then to what the box must look like.")
def shape(c):
    page(c, FULL, 2.2)
    def card(x, y, w, t, colour):
        c.rounded_rect(x, y - 0.62, x + w, y + 0.62, 0.12, color=colour, width=1.1, fill=tint(colour, 0.92))
        words(c, x + w / 2, y, t, line=0.45)
    y = 4.35
    cross(c, 0.6, y, 0.2)
    card(1.3, y, 3.4, ["the box looks", "like a cube"], AXIS)
    c.path([(4.8, y), (5.5, y)], color=AXIS, width=1.3, arrow="->")
    card(5.6, y, 3.0, "“cubic”", AXIS)
    y = 1.35
    hook(c, 0.6, y, 0.24)
    card(1.3, y, 3.4, ["which moves", "work?"], FIRST)
    c.path([(4.8, y), (5.5, y)], color=FIRST, width=1.3, arrow="->")
    card(5.6, y, 3.0, "the system", FIRST)
    c.path([(8.7, y), (9.4, y)], color=FIRST, width=1.3, arrow="->")
    card(9.5, y, 3.6, ["what the box", "must look like"], FIRST)


@figure("m2-02-summary-patterns", size=(FULL, 2.4), kind="story",
        alt="Five small pictures in a row, joined by arrows. The signs of the turns 2, 3, 4 and 6. A net of points. An arrow that turns and climbs. The "
            "number 230. A cell with two molecules and the symbol P 2 1.")
def summary(c):
    page(c, FULL, 2.4)
    w = 2.36
    names = (["turns", "that fit"], ["14 lattices"], ["moves", "with a push"], ["230 groups"], ["a symbol", "fills a cell"])
    for k, t in enumerate(names):
        x = 0.12 + 2.72 * k
        c.rounded_rect(x, 1.75, x + w, 5.6, 0.12, color=GREY, width=0.8)
        words(c, x + w / 2, 0.95, t, line=0.45)
        if k:
            c.path([(x - 0.33, 3.68), (x - 0.03, 3.68)], color="ink", width=1.0, arrow="->")
    for k, n in enumerate((2, 3, 4, 6)):
        X, Y = 0.12 + w / 2 + (-0.5 if k % 2 == 0 else 0.5), 4.45 - 1.45 * (k // 2)
        sign(c, (X, Y), n, 0.24)
        words(c, X, Y - 0.55, str(n), colour="mutedtext")
    x = 2.84
    for i in range(3):
        for j in range(4):
            c.circle((x + 0.42 + 0.62 * i + 0.09 * j, 2.4 + 0.82 * j), 0.09, fill=FIRST, color=None)
    c.path([(x + 0.42 + 0.62 * i + 0.09 * j, 2.4 + 0.82 * j) for i, j in ((0, 0), (1, 0), (1, 1), (0, 1))], closed=True, color=FIRST, width=1.1)
    x = 5.56 + w / 2
    c.segment((x, 2.1), (x, 5.25), color=AXIS, width=1.2)
    q = np.linspace(0, 1, 90)
    climb = [(x + 0.72 * math.cos(2 * math.pi * (1.5 * u - 0.05)), 2.4 + 2.45 * u + 0.2 * math.sin(2 * math.pi * (1.5 * u - 0.05))) for u in q]
    c.path(climb, color=SECOND, width=1.7, arrow="->")
    words(c, 8.28 + w / 2, 3.95, "230", size="huge", colour=FIRST)
    c.label((8.28 + w / 2, 2.9), "P2_1/c,\\ P\\bar 1", pos="center", color=GREY)
    sugar = [a for a in atoms(3500015) if a[1] != "H"]
    s = Space(Cell.of(3500015, up="b"), 0.00165, (11.0 + w / 2, 3.95), -20.0, 12.0)
    s.frame(width=0.6)
    pairs = bonds(sugar, 3500015)
    molecule(s, sugar, pairs, 0.045, 0.0, 0.9)
    up = 0.0 if np.mean([p[1] for _, _, p in sugar]) < 0.5 else -1.0
    molecule(s, [(n, e, np.array([1 - p[0], p[1] + 0.5 + up, 1 - p[2]])) for n, e, p in sugar], pairs, 0.045, 0.55, 0.9)
    s.draw(c)
    c.label((11.0 + w / 2, 2.25), "P2_1", pos="center", color=AXIS)

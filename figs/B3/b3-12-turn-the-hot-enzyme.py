"""B3, Chapter 12, fig:pcr-hot-enzyme. The polymerase of the hot spring at work, from the entry 3KTQ (_b3_12_hot.py): all of it on the left, and the next letter close up on the right. The moving figure is interactive/turn-the-hot-enzyme."""

import itertools
import math

from _b3 import tint
from _b3_01 import words
from _b3_12 import GLOW, SHORT_ONE, TO_RIGHT, page
from _b3_12_hot import CHAIN, LETTER, METAL, PAIRS, PATTERN, PRIMER, TIP, places
from chb.figlib import FULL, figure

BALL = {"C": "#43474D", "N": "#0353C9", "O": "#C30503", "P": "#FFA621"}
SIGNS = [w.split(":")[0] for w in LETTER.split()]


def look(turn, tilt, scale, middle, x, y):
    a, b = math.radians(turn), math.radians(tilt)

    def at(p):
        u, v, w = (p[k] - middle[k] for k in range(3))
        u, w = u * math.cos(a) + w * math.sin(a), w * math.cos(a) - u * math.sin(a)
        return x + scale * u, y + scale * (v * math.cos(b) - w * math.sin(b)), v * math.sin(b) + w * math.cos(b)
    return at


@figure("b3-12-turn-the-hot-enzyme", size=(FULL, 3.3), aspect="auto", kind="molecule-3d",
        alt="On the left a protein as a winding pale green band with a groove. An orange and a blue strand with their pairs lie in it. On the right the next letter close up as balls and sticks: its ring, its sugar and three phosphorus atoms, two green metal ions beside them, and the orange end of the primer.")
def hot_enzyme(c):
    page(c, FULL, 3.3)
    parts = []

    def piece(at, pts, ink, wide, edge=1.6):
        q = [at(p) for p in pts]
        parts.append((sum(p[2] for p in q) / len(q), q, ink, wide, edge))
    at = look(20, 10, 0.088, (0, 0, 0), 4.2, 4.2)
    chain, one, two = places(CHAIN), places(PRIMER), places(PATTERN)
    for k in range(0, len(chain) - 2, 2):
        piece(at, chain[k:k + 3], tint("#0F6868", 0.45), 2.0)
    for row, ink in ((one, TO_RIGHT), (two, SHORT_ONE)):
        for a, b in itertools.pairwise(row):
            piece(at, (a, b), ink, 3.2)
    for p in places(PAIRS):
        piece(at, (p[:3], p[3:]), "#94A3B8", 1.8, 1.0)
    for _, q, ink, wide, edge in sorted(parts, key=lambda p: p[0]):
        c.path([p[:2] for p in q], color="white", width=wide + edge)
        c.path([p[:2] for p in q], color=ink, width=wide)
    letter, metal = places(LETTER), places(METAL)
    for p in letter:
        c.circle(at(p)[:2], 0.06, fill="#FFA621", color="#1F2937", width=0.4)
    for p in metal:
        c.circle(at(p)[:2], 0.1, fill=GLOW, color="#14532D", width=0.6)
    m = [sum(p[k] for p in letter) / len(letter) for k in range(3)]
    at = look(20, 10, 0.42, m, 10.9, 4.2)
    if not 3.3 < math.dist(TIP, letter[[k for k, s in enumerate(SIGNS) if s == "P"][0]]) < 3.6 and not any(3.3 < math.dist(TIP, p) < 3.6 for p, s in zip(letter, SIGNS, strict=True) if s == "P"):
        raise ValueError("the end of the primer is not 3.4 angstroms from the first phosphorus")
    parts = [((at(a)[2] + at(b)[2]) / 2, at(a), at(b), None, 0) for a, b in itertools.combinations(letter, 2) if math.dist(a, b) < 1.85]
    parts += [(at(p)[2] + 0.4, at(p), None, BALL[s], 0.2) for p, s in zip(letter, SIGNS, strict=True)]
    parts += [(at(p)[2] + 0.4, at(p), None, GLOW, 0.27) for p in metal] + [(at(TIP)[2] + 0.4, at(TIP), None, TO_RIGHT, 0.24)]
    for _, a, b, ink, r in sorted(parts, key=lambda p: p[0]):
        if b:
            c.segment(a[:2], b[:2], color="#475569", width=2.6)
        else:
            c.circle(a[:2], r, fill=ink, color="#1F2937", width=0.7)
    c.segment((0.3, 0.85), (0.3 + 1.76, 0.85), width=1.2)
    words(c, 0.3, 0.5, "2 nm", "right")
    c.segment((8.4, 0.85), (8.4 + 2.1, 0.85), width=1.2)
    words(c, 8.4, 0.5, "0.5 nm", "right")
    for k, (ink, t) in enumerate(((TO_RIGHT, "primer"), (SHORT_ONE, "pattern"), (tint("#0F6868", 0.45), "enzyme"))):
        c.circle((0.35, 7.95 - 0.45 * k), 0.12, fill=ink, color=None)
        words(c, 0.6, 7.95 - 0.45 * k, t, "right")
    for k, (ink, t) in enumerate(((GLOW, "two metal ions"), ("#FFA621", "phosphorus"), (TO_RIGHT, "end of the primer"))):
        c.circle((9.6, 7.95 - 0.45 * k), 0.12, fill=ink, color=None)
        words(c, 9.85, 7.95 - 0.45 * k, t, "right")

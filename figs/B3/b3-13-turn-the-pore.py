"""B3, Chapter 13, fig:sqc-turn-the-pore. The pore CsgG from the entry 4UV3 (_b3_13_pore.py): from the side on the left, from above on the right. The moving figure is interactive/turn-the-pore."""

import math

from _b3 import tint
from _b3_01 import words
from _b3_12 import TO_RIGHT, page
from _b3_13_pore import ASN55, BONDS, CHAIN, PHE56, TYR51, places, turned
from chb.figlib import FULL, figure

INKS = ("#0F6868", "#5AA3A3", "#7C6BB0")
SIDES = {"TYR51": TYR51, "ASN55": ASN55, "PHE56": PHE56}


def look(turn, tilt, scale, x, y):
    a, b = math.radians(turn), math.radians(tilt)

    def at(p):
        u, v, w = p[0], p[1] + 7.5, p[2]
        u, w = u * math.cos(a) + w * math.sin(a), w * math.cos(a) - u * math.sin(a)
        return x + scale * u, y + scale * (v * math.cos(b) - w * math.sin(b)), v * math.sin(b) + w * math.cos(b)
    return at


def ring(c, at, wide):
    parts = []

    def piece(pts, ink, w, edge):
        q = [at(p) for p in pts]
        parts.append((sum(p[2] for p in q) / len(q), q, ink, w, edge))
    for k in range(9):
        for text in CHAIN.split("/"):
            row = [turned(p, k) for p in places(text)]
            for n in range(0, len(row) - 1, 2):
                piece(row[n:n + 3], INKS[k % 3], wide, 1.3)
        for name, text in SIDES.items():
            atoms = [turned(p, k) for p in places(text)]
            for a, b in BONDS[name]:
                piece((atoms[a], atoms[b]), TO_RIGHT, wide * 0.7, 0.5)
    for _, q, ink, w, edge in sorted(parts, key=lambda p: p[0]):
        c.path([p[:2] for p in q], color="white", width=w + edge)
        c.path([p[:2] for p in q], color=ink, width=w)


@figure("b3-13-turn-the-pore", size=(FULL, 3.1), aspect="auto", kind="molecule-3d",
        alt="A ring of nine protein chains in three colours that take turns. On the left it stands as from the side: a broad upper part and a narrower lower part. On the right you look down on it: a wheel with nine parts, and in its middle a small round hole with an orange border of side chains.")
def the_pore(c):
    page(c, FULL, 3.1)
    ring(c, look(20, 0, 0.0535, 3.5, 4.05), 1.7)
    ring(c, look(0, 90, 0.0535, 10.1, 4.05), 1.7)
    words(c, 3.5, 7.6, "from the side")
    words(c, 10.1, 7.6, "from above")
    c.segment((0.2, 0.55), (0.2 + 50 * 0.0535, 0.55), width=1.2)
    words(c, 0.2, 0.22, "5 nm", "right")
    c.circle((4.2, 0.35), 0.12, fill=TO_RIGHT, color=None)
    words(c, 4.45, 0.35, "the 27 side chains around the hole", "right")

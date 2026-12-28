"""B3, Chapter 10, fig:swi-turn-repressor. The entry 1EFA from the side and along the DNA: the atoms CA of two chains, the phosphorus atoms and the middles of the two small molecules. Places in angstroms from data/B3/repressor-on-dna/extract/places.csv. The moving figure is interactive/turn-repressor-on-dna."""

import itertools

from _b3 import DNA, EDGE, PHOSPHORUS, PROTEIN, page, tint
from _b3_01 import words
from _b3_10 import rows
from chb.figlib import FULL, figure

INK = {"A": PROTEIN, "B": "#5BA8A0", "D": DNA, "E": tint(DNA, 0.45)}
PLACES = [(r["chain"], int(r["number"]), r["atom"], (float(r["x_A"]), float(r["y_A"]), float(r["z_A"]))) for r in rows("repressor-on-dna/extract/places")]


def look(c, x, y, scale, end):
    """end=False: the DNA runs from left to right. end=True: you look along it."""
    def at(p):
        u, v, w = p
        return (x + scale * (-w if end else u), y + scale * v, u if end else w)
    parts = []
    for ch in "ABDE":
        way = [(n, at(p)) for k, n, a, p in PLACES if k == ch and a == ("CA" if ch in "AB" else "P")]
        for (n, a), (m, b) in itertools.pairwise(way):
            if m == n + 1:
                parts.append(((a[2] + b[2]) / 2, "s", a, b, INK[ch], 1.5 if ch in "AB" else 2.6))
        if ch in "DE":
            parts += [(a[2] + 0.5, "p", a, None, PHOSPHORUS, 0) for _, a in way]
    parts += [(200, "g", at(p), None, "#FACC15", 0) for k, n, a, p in PLACES if a == "sugar"]
    for _, kind, a, b, ink, w in sorted(parts, key=lambda q: q[0]):
        if kind == "s":
            c.segment(a[:2], b[:2], color="white", width=w + 1.3)
            c.segment(a[:2], b[:2], color=ink, width=w)
        elif kind == "p":
            c.circle(a[:2], 1.3 * scale, fill=ink, color="#7C2D12", width=0.5)
        else:
            c.circle(a[:2], 3.6 * scale, fill=ink, color="#78350F", width=0.9)


@figure("b3-10-turn-repressor-on-dna", size=(FULL, 3.4), aspect="auto", kind="molecule-3d",
        alt="A protein of two chains on a short helix of DNA, on the left from the side and on the right along the DNA. Two small heads touch the DNA, and two large bodies stand above them. A large yellow dot in each body marks the pocket, far from the DNA.")
def turn_repressor(c):
    page(c, FULL, 3.4)
    look(c, 3.6, 1.75, 0.082, False)
    look(c, 10.1, 1.75, 0.082, True)
    words(c, 3.4, 0.3, "from the side")
    words(c, 10.1, 0.3, "along the DNA")
    words(c, 6.75, 5.95, "pocket")
    c.segment((6.1, 5.9), (3.5, 5.62), color=EDGE, width=0.7)
    c.segment((7.4, 5.9), (8.85, 5.66), color=EDGE, width=0.7)
    words(c, 6.75, 2.45, "head")
    c.segment((6.35, 2.45), (5.35, 2.5), color=EDGE, width=0.7)
    c.segment((0.25, 0.75), (0.25 + 1.64, 0.75), width=1.2)
    words(c, 0.25, 0.4, "2 nm", "right")

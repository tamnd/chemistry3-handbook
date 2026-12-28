"""B3, Chapter 11, fig:gtl-turn-the-reader. The entry 1ERI from the side and along the DNA: the atoms CA of both halves and the phosphorus atoms. Places in angstroms from data/B3/scissors-and-insulin/extract/scissors.csv. The moving figure is interactive/turn-the-reader."""

import itertools

from _b3 import DNA, PHOSPHORUS, PROTEIN, page, tint
from _b3_01 import words
from _b3_11 import rows
from chb.figlib import FULL, figure

INK = {"A": PROTEIN, "C": "#5BA8A0", "B": DNA, "D": tint(DNA, 0.45)}
PLACES = [(r["chain"], int(r["number"]), r["atom"], (float(r["x_A"]), float(r["y_A"]), float(r["z_A"]))) for r in rows("scissors-and-insulin/extract/scissors")]


def look(c, x, y, scale, along):
    """along=False: the DNA runs from left to right. along=True: you look along it."""
    def at(p):
        u, v, w = p
        return x + scale * (-w if along else u), y + scale * v, u if along else w
    parts = []
    for ch in "ACBD":
        way = [(n, at(p)) for k, n, a, p in PLACES if k == ch and a == ("CA" if ch in "AC" else "P")]
        for (n, a), (m, b) in itertools.pairwise(way):
            if m == n + 1:
                parts.append(((a[2] + b[2]) / 2, a, b, INK[ch], 1.5 if ch in "AC" else 3.0))
        if ch in "BD":
            parts += [(a[2] + 0.5, a, None, PHOSPHORUS, 0) for _, a in way]
    for _, a, b, ink, w in sorted(parts, key=lambda q: q[0]):
        if b:
            c.segment(a[:2], b[:2], color="white", width=w + 1.3)
            c.segment(a[:2], b[:2], color=ink, width=w)
        else:
            c.circle(a[:2], 1.3 * scale, fill=ink, color="#7C2D12", width=0.5)


@figure("b3-11-turn-the-reader", size=(FULL, 2.35), aspect="auto", kind="molecule-3d",
        alt="A protein of two equal chains, dark and light green, on a short piece of DNA, on the left from the side and on the right along the DNA. The chains stand side by side above the DNA, and from the end one sees that they reach down on both sides of the helix.")
def turn_reader(c):
    page(c, FULL, 2.35)
    look(c, 3.6, 2.1, 0.082, False)
    look(c, 10.1, 2.1, 0.082, True)
    words(c, 3.6, 0.35, "from the side")
    words(c, 10.1, 0.35, "along the DNA")
    c.segment((6.05, 0.6), (6.05 + 1.64, 0.6), width=1.2)
    words(c, 6.87, 0.9, "2 nm")

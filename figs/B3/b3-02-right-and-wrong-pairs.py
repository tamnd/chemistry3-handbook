"""B3, Chapter 2, fig:dhm-right-and-wrong. Four pairs in the frame of a right pair. In the wrong ones the two bases slide against each other until the groups named in SLIDE are 2.85 angstroms apart; the shift is computed."""

import math

from _b3 import DNA, WRONG, page, tint
from _b3_01 import words
from _b3_02 import ATOMS, SOFT, base, dots, frame
from chb.figlib import FULL, figure

S = 0.40
SLIDE = {"GT": (("O6", "N3"), ("N1", "O2")), "AC": (("N6", "N3"), ("N1", "O2"))}


def slide(a, b):
    """The shift (across, along) of both bases, half for each, that brings the two pairs of atoms to 2.85 angstroms. Of the ways to do it, the one with the bonds straight across is taken."""
    best = None
    for i in range(0, 61):
        for j in range(-20, 21):
            x, y = i * 0.05, j * 0.05
            far = [math.hypot(ATOMS[a][m][0] - x / 2 - ATOMS[b][n][0] - x / 2, ATOMS[a][m][1] + y / 2 + ATOMS[b][n][1] + y / 2) for m, n in SLIDE[a + b]]
            level = sum((ATOMS[a][m][0] - ATOMS[b][n][0] - x) ** 2 for m, n in SLIDE[a + b])
            miss = sum((d - 2.85) ** 2 for d in far) + 0.02 * level
            if best is None or miss < best[0]:
                best = (miss, x, y, far)
    if best[0] > 0.06:
        raise ValueError(f"{a}{b}: {best}")
    return best[1], best[2]


@figure("b3-02-right-and-wrong-pairs", size=(FULL, 3.6), aspect="auto", kind="structure",
        alt="Four pairs between two dashed lines that mark the places of the sugars of a right pair. A with T has two dotted lines and G with C has three. In G with T the bases are shifted against each other, T up and G down, and two dotted lines join them. A with C is shifted in the same way and has one dotted line.")
def right_and_wrong(c):
    page(c, FULL, 3.6)
    half = 5.37 * S
    places = (("A", "T", 3.4, 7.0, "two bonds, in the frame"), ("G", "C", 10.2, 7.0, "three bonds, in the frame"),
              ("G", "T", 3.4, 2.85, "two bonds, out of the frame"), ("A", "C", 10.2, 2.85, "one bond, out of the frame"))
    for a, b, x, y, text in places:
        wrong = a + b in SLIDE
        dx, dy = slide(a, b) if wrong else (0, 0)
        for u in (-1, 1):
            c.segment((x + u * half, y - 1.55), (x + u * half, y + 1.65), color="#94A3B8", width=1.0, dash="dashed")
        p = base(c, a, frame((x, y), S, False, (-dx / 2, dy / 2)), tint(DNA, 0.88), room=0.155)
        q = base(c, b, frame((x, y), S, True, (dx / 2, dy / 2)), tint(SOFT if not wrong else WRONG, 0.85), room=0.155)
        links = {"AT": (("HN6", "O4"), ("N1", "HN3")), "GC": (("O6", "HN4"), ("HN1", "N3"), ("HN2", "O2")), "GT": (("O6", "HN3"), ("HN1", "O2")), "AC": (("HN6", "N3"),)}[a + b]
        for m, n in links:
            dots(c, p[m], q[n], a=0.14, b=0.14)
        for w, at in ((a, p), (b, q)):
            c.circle(at["C1'"], 0.09, fill=WRONG if wrong else DNA, color="white", width=0.6)
        words(c, x, y - (2.45 if wrong else 2.1), f"{a} with {b}: {text}", colour=WRONG if wrong else "ink")

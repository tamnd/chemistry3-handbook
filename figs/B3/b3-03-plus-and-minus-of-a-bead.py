"""B3, Chapter 3, fig:pkg-plus-minus. The charges of the eight proteins, middle and tails, counted from the list of units of entry 1KX5, and those of the DNA."""

import math

from _b3 import page, tint
from _b3_01 import lines, words
from _b3_03 import MINUS, PLUS, path
from chb.figlib import FULL, figure

TAILS = {"H3": (1, 37, 999, 999), "H4": (1, 20, 999, 999), "H2A": (1, 14, 120, 129), "H2B": (1, 30, 999, 999)}
KIND = dict(zip("ABCDEFGH", ["H3", "H4", "H2A", "H2B"] * 2, strict=True))
WITHOUT_A_PLACE = [(chain, 0, name) for chain in "DH" for name in ("Pro", "Glu", "Pro")]     # the entry lists them, they stand before unit 1


def count():
    """Plus and minus of the folded middle and of the tails."""
    out = {("mid", 1): 0, ("mid", -1): 0, ("tail", 1): 0, ("tail", -1): 0}
    for chain, n, name in [*(r[:3] for r in path()[2]), *WITHOUT_A_PLACE]:
        s = {"Lys": 1, "Arg": 1, "Asp": -1, "Glu": -1}.get(name)
        if s:
            a, b, d, e = TAILS[KIND[chain]]
            out["tail" if int(n) <= b or d <= int(n) <= e else "mid", s] += 1
    return out


def block(c, x, y, n, ink, pale=0.0, step=0.235, high=7):
    """n small circles in columns of seven; (x, y) is the upper left one. Gives the x after the last column."""
    for k in range(n):
        p = (x + step * (k // high), y - step * (k % high))
        c.circle(p, 0.088, fill=tint(ink, pale) if pale < 1 else "white", color=ink, width=0.6)
    return x + step * (math.ceil(n / high) - 1)


@figure("b3-03-plus-and-minus-of-a-bead", size=(FULL, 2.1), aspect="auto", kind="particles",
        alt="Rows of small circles, one for each charge. The eight proteins have 84 plus on their tails, 136 plus in their folded middle and 74 minus. The DNA has 292 minus. After the proteins have balanced 146 of them, 146 are left.")
def charges(c):
    page(c, FULL, 2.1)
    n = count()
    if [n["tail", 1], n["mid", 1], n["tail", -1] + n["mid", -1]] != [84, 136, 74]:
        raise ValueError(f"{n}")
    for y, name in ((4.35, ("eight", "proteins")), (1.75, ("DNA", ""))):
        lines(c, 0.15, y - 0.5 if name[1] else y - 0.7, [w for w in name if w], "right")
    x = 1.95
    for m, ink, pale, text in ((84, PLUS, 0, "84 plus, on the tails"), (136, PLUS, 0.6, "136 plus, in the middle"), (74, MINUS, 0, "74 minus")):
        e = block(c, x, 4.35, m, ink, pale)
        words(c, (x + e) / 2, 4.85, text)
        x = e + 0.62
    x = 1.95
    for m, pale, text in ((146, 0, "146 minus, balanced by the proteins"), (146, 1, "146 minus, left over")):
        e = block(c, x, 1.75, m, MINUS, pale)
        words(c, (x + e) / 2, 2.25, text)
        x = e + 0.62

"""B3, Chapter 4, fig:rpl-right-and-wrong. A pair of A and T and a pair of G and T in the outline that the right pairs share. The flat letters have their usual lengths and angles. In the wrong pair T is moved, without a turn, 1.9 angstroms, until O2 of T stands opposite N1 of G and N3 of T opposite O6 of G, 2.85 angstroms away."""

import itertools
import math

from _b3 import GREY, RIGHT, WRONG, page, tint
from _b3_01 import words
from _b3_strand import FILL
from chb.figlib import FULL, figure

FLAT = {"A": {"C1'": (-2.479, 5.346), "N9": (-1.291, 4.498), "C8": (0.024, 4.897), "N7": (0.877, 3.902), "C5": (0.071, 2.771), "C6": (0.369, 1.398), "N6": (1.611, 0.909), "N1": (-0.668, 0.532), "C2": (-1.912, 1.023), "N3": (-2.320, 2.290), "C4": (-1.267, 3.124)},
        "G": {"C1'": (-2.477, 5.399), "N9": (-1.289, 4.551), "C8": (0.023, 4.962), "N7": (0.870, 3.969), "C5": (0.071, 2.833), "C6": (0.424, 1.460), "O6": (1.554, 0.955), "N1": (-0.700, 0.641), "C2": (-1.999, 1.087), "N2": (-2.949, 0.139), "N3": (-2.342, 2.364), "C4": (-1.265, 3.177)},
        "T": {"C1'": (-2.481, 5.354), "N1": (-1.284, 4.500), "C2": (-1.462, 3.135), "O2": (-2.562, 2.608), "N3": (-0.298, 2.407), "C4": (0.994, 2.897), "O4": (1.944, 2.119), "C5": (1.106, 4.338), "C7": (2.466, 4.961), "C6": (-0.024, 5.057)},
        "C": {"C1'": (-2.477, 5.402), "N1": (-1.285, 4.542), "C2": (-1.472, 3.158), "O2": (-2.628, 2.709), "N3": (-0.391, 2.344), "C4": (0.837, 2.868), "N4": (1.875, 2.027), "C5": (1.056, 4.275), "C6": (-0.023, 5.068)}}
BIG = 1.8                                         # how far an atom reaches, in angstroms


def left(letter):
    """The long letter: its place on the page, with the long way of the pair to the right."""
    return {n: (-y, x) for n, (x, y) in FLAT[letter].items()}


def right(letter, dx=0.0, dy=0.0):
    return {n: (y + dy, x + dx) for n, (x, y) in FLAT[letter].items()}


def moved():
    """The place of T beside G: both hydrogen bonds lie level, and they are 2.85 angstroms long in the mean."""
    g, t = left("G"), right("T")
    ties = ((g["N1"], t["O2"]), (g["O6"], t["N3"]))
    up = sum(p[1] - q[1] for p, q in ties) / 2
    along = 2.85 - sum(q[0] - p[0] for p, q in ties) / 2
    return max(abs(math.dist(p, (q[0] + along, q[1] + up)) - 2.85) for p, q in ties), up, along


for _a, _b, _pairs in (("A", "T", (("N6", "O4"), ("N1", "N3"))), ("G", "C", (("O6", "N4"), ("N1", "N3"), ("N2", "O2")))):
    for _m, _n in _pairs:
        if not 2.7 < math.dist(left(_a)[_m], right(_b)[_n]) < 3.05:
            raise ValueError("a right pair does not fit")
for _k in "AGTC":
    if sum(1.2 < math.dist(p, q) < 1.56 for p, q in itertools.combinations(FLAT[_k].values(), 2)) != len(FLAT[_k]) + (1 if _k in "AG" else 0):
        raise ValueError("a letter has a wrong number of bonds")
MISS, DX, DY = moved()
if MISS > 0.08 or not 1.6 < DX < 2.1:
    raise ValueError("the wrong pair does not hold")


def draw(c, x, y, s, one, two, ties, outline, bad):
    def at(p):
        return x + s * p[0], y + s * p[1]
    for grow, ink in ((0.07, GREY), (0.0, "#EEF1F5")):
        for p in outline:
            c.circle(at(p), s * (BIG + grow), fill=ink, color=None)
    for letter, places in ((bad[0], one), (bad[1], two)):
        for n, p in places.items():
            if n != "C1'":
                c.circle(at(p), 0.62 * s, fill=tint(FILL[letter], 0.45), color=None)
        for (m, p), (n, q) in itertools.combinations(places.items(), 2):
            if math.dist(p, q) < 1.56:
                c.segment(at(p), at(q), color="#374151", width=1.6)
        for n, p in places.items():
            if n[0] in "NO":
                c.circle(at(p), 0.17, fill="white", color=None)
                words(c, *at(p), n[0], colour="#2563EB" if n[0] == "N" else "#B91C1C")
        words(c, *at((places["C1'"][0] * 1.02, places["C1'"][1] - 1.0)), "sugar", colour="mutedtext")
    for m, n in ties:
        a, b = at(one[m]), at(two[n])
        u = [a[k] + (b[k] - a[k]) * 0.17 / math.dist(a, b) for k in (0, 1)], [b[k] - (b[k] - a[k]) * 0.17 / math.dist(a, b) for k in (0, 1)]
        c.segment(tuple(u[0]), tuple(u[1]), color=RIGHT, width=1.6, dash="dashed")


@figure("b3-04-right-and-wrong-in-the-pocket", size=(FULL, 2.75), aspect="auto", kind="structure",
        alt="Two flat pairs in the same grey outline. On the left A and T fill it, with two broken lines between them. On the right G and T: T is shifted up, a part of it lies outside the outline above, and below it the outline is empty.")
def right_and_wrong(c):
    page(c, FULL, 2.75)
    outline = [p for a, b in (("A", "T"), ("G", "C")) for part in (left(a), right(b)) for p in part.values()]
    s = 0.44
    draw(c, 3.35, 3.4, s, left("A"), right("T"), (("N6", "O4"), ("N1", "N3")), outline, "AT")
    t = right("T", DX, DY)
    draw(c, 10.2, 3.4, s, left("G"), t, (("N1", "O2"), ("O6", "N3")), outline, "GT")
    words(c, 3.35, 0.35, "A and T: it fits")
    words(c, 10.2, 0.35, "G and T: it does not")
    top = t["C7"]
    words(c, 10.2 + s * top[0] - 0.1, 3.4 + s * top[1] + 0.75, "sticks out", colour=WRONG)
    words(c, 10.2 + s * 3.4, 3.4 - s * 2.6, "a gap", colour=WRONG)

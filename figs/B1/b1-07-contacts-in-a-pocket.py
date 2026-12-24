"""B1, Chapter 7, fig:enz-pocket. The first sugar unit of the file 1HEW on paper, with its hydrogen bonds. The four distances are computed from
data/B1/lysozyme-pocket; the places on the page are not to scale."""

import csv
import math
from pathlib import Path

from _b1 import OILY, POLAR, PROTEIN, STRUT, page, tint
from _b1_07 import GREY, bond, letter, wedge
from chb.figlib import FULL, figure

DATA = Path(__file__).resolve().parents[2] / "data" / "B1" / "lysozyme-pocket" / "extract" / "atoms.csv"
with DATA.open(encoding="utf-8") as f:
    AT = {(r["place"], r["atom"]): tuple(float(r[k]) for k in "xyz") for r in csv.DictReader(f)}


def far(a, b):
    """The distance of two atoms in Å with two digits."""
    return f"{math.dist(AT[a], AT[b]):.2f}"


BONDS = {"O6": far(("1", "O6"), ("62", "NE1")), "O3": far(("1", "O3"), ("63", "NE1")),
         "N2": far(("1", "N2"), ("107", "O")), "O7": far(("1", "O7"), ("59", "N"))}
assert BONDS == {"O6": "2.91", "O3": "2.91", "N2": "2.80", "O7": "2.84"}


@figure("b1-07-contacts-in-a-pocket", size=(FULL, 3.3), kind="structure",
        alt="A ring of six atoms with its side groups in a pocket. Four dotted lines go to the protein: from the OH at the top left to the N H of "
            "Trp 62, 2.91 ångström; from the OH at the bottom left to the N H of Trp 63, 2.91; from the N H of the extra group to a C=O of the backbone at Ala "
            "107, 2.80; and from its C=O to an N H of the backbone at Asn 59, 2.84. A brown arc, Trp 108, lies around the CH3.")
def draw(c):
    page(c, FULL, 3.3)
    c.rounded_rect(0.2, 0.2, 13.2, 8.1, 0.5, fill=tint(PROTEIN, 0.86), color=None)
    c.path([(2.6, 1.9), (2.35, 4.3), (2.75, 6.6), (4.2, 7.5), (7.0, 7.55), (9.4, 6.7), (10.7, 5.3), (11.0, 3.4), (10.2, 1.9), (8.2, 1.35), (5.0, 1.25), (3.2, 1.45), (2.6, 1.9)],
           fill="white", color=tint(PROTEIN, 0.4), width=0.8, closed=True, smooth=True)
    r, m = 1.05, (6.0, 4.75)
    p = {a: (m[0] + r * math.cos(math.radians(t)), m[1] + r * math.sin(math.radians(t)))
         for a, t in (("C1", 0), ("O5", 60), ("C5", 120), ("C4", 180), ("C3", 240), ("C2", 300))}
    for a, b, cut in (("C1", "C2", (0, 0)), ("C2", "C3", (0, 0)), ("C3", "C4", (0, 0)), ("C4", "C5", (0, 0)), ("C5", "O5", (0, 0.17)), ("O5", "C1", (0.17, 0))):
        bond(c, p[a], p[b], 1, cut)
    letter(c, p["O5"], "O")
    # the side groups. Towards you: C1-O1, C3-O3, C5-C6. Away: C2-N2, C4-O4
    q = {"O1": (8.0, 5.1), "N2": (6.95, 2.95), "O3": (4.95, 2.9), "O4": (3.9, 4.75), "C6": (4.95, 6.6)}
    wedge(c, p["C1"], q["O1"], 1, 0.18)
    wedge(c, p["C2"], q["N2"], -1, 0.18)
    wedge(c, p["C3"], q["O3"], 1, 0.18)
    wedge(c, p["C4"], q["O4"], -1, 0.18)
    wedge(c, p["C5"], q["C6"], 1, 0)
    o6 = (3.95, 6.25)
    bond(c, q["C6"], o6, 1, (0, 0.18))
    c.label((q["O1"][0] - 0.11, q["O1"][1]), r"\mathrm{OH}", pos="right", gap=0)
    for o, h in ((o6, (3.75, 6.85)), (q["O3"], (5.2, 2.3))):               # O takes the bond, its own H points away
        letter(c, o, "O")
        letter(c, h, "H")
        bond(c, o, h, 1, (0.17, 0.15))
    letter(c, q["O4"], "O")
    c.path([(3.72, 4.75), (3.0, 4.75)], color=GREY, width=1.1, dash="dashed")
    c.text((3.2, 4.85), STRUT + "unit 2", pos="above", color=GREY, gap=2)
    # the extra group
    letter(c, q["N2"], "N")
    h = (6.7, 2.4)
    letter(c, h, "H")
    bond(c, q["N2"], h, 1, (0.17, 0.14))
    c7, o7, c8 = (7.95, 3.05), (8.35, 3.95), (8.7, 2.4)
    bond(c, q["N2"], c7, 1, (0.18, 0))
    bond(c, c7, o7, 2, (0, 0.18))
    bond(c, c7, c8, 1, (0, 0.18))
    letter(c, o7, "O")
    c.label((c8[0] - 0.11, c8[1]), r"\mathrm{CH_3}", pos="right", gap=0)
    # the oily corner
    c.arc((8.95, 2.42), 0.75, -100, 35, color=OILY, width=3.0)
    c.text((10.2, 1.3), STRUT + "Trp 108", pos="right", color=OILY, gap=0)
    # the partners: the atom that ends the bond, its H or O, the direction into the protein
    def partner(first, second, a, b, tail, words, at, pos, value, colour, side):
        letter(c, a, first, colour)
        letter(c, b, second, colour)
        bond(c, a, b, 2 if first == "O" else 1, (0.17, 0.15), colour)
        c.path([(b[0] + 0.17 * (tail[0] - b[0]) / math.dist(b, tail), b[1] + 0.17 * (tail[1] - b[1]) / math.dist(b, tail)), tail], color=colour, width=1.1)
        for k, w in enumerate(words):
            c.text((at[0], at[1] - 0.42 * k), STRUT + w, pos=pos, color=colour, gap=0)

    def dots(a, b, value, pos):
        d = math.dist(a, b)
        u = ((b[0] - a[0]) / d, (b[1] - a[1]) / d)
        s, e = (a[0] + 0.2 * u[0], a[1] + 0.2 * u[1]), (b[0] - 0.2 * u[0], b[1] - 0.2 * u[1])
        c.segment(s, e, color="accent", width=1.6, dash="dotted")
        c.text(((s[0] + e[0]) / 2, (s[1] + e[1]) / 2), STRUT + value, pos=pos, color="accent", gap=4)
    partner("H", "N", (2.35, 6.3), (1.75, 6.35), (1.2, 6.75), ["Trp 62"], (0.55, 7.2), "right", "", POLAR, 1)
    dots(o6, (2.35, 6.3), BONDS["O6"], "below")
    partner("H", "N", (2.75, 2.25), (2.2, 1.95), (1.6, 1.6), ["Trp 63"], (0.55, 1.25), "right", "", POLAR, 1)
    dots(q["O3"], (2.75, 2.25), BONDS["O3"], "above")
    ca = (6.35, 0.75)
    letter(c, (6.5, 1.45), "O", PROTEIN)
    bond(c, ca, (6.5, 1.45), 2, (0, 0.17), PROTEIN)
    c.path([(5.8, 0.5), ca, (6.95, 0.5)], color=PROTEIN, width=1.1)
    c.text((7.1, 0.62), STRUT + "Ala 107, backbone", pos="right", color=PROTEIN, gap=0)
    dots(h, (6.5, 1.45), BONDS["N2"], "left")
    hn, n = (10.05, 4.55), (10.6, 4.75)
    letter(c, hn, "H", PROTEIN)
    letter(c, n, "N", PROTEIN)
    bond(c, hn, n, 1, (0.14, 0.17), PROTEIN)
    c.path([(10.95, 5.35), (10.7, 4.92)], color=PROTEIN, width=1.1)
    c.path([(10.76, 4.68), (11.25, 4.45)], color=PROTEIN, width=1.1)
    c.text((11.35, 4.95), STRUT + "Asn 59,", pos="right", color=PROTEIN, gap=0)
    c.text((11.35, 4.53), STRUT + "backbone", pos="right", color=PROTEIN, gap=0)
    dots(o7, hn, BONDS["O7"], "above")
    c.text((8.5, 6.5), STRUT + "a longer chain", color=GREY)
    c.text((8.5, 6.1), STRUT + "goes on here", color=GREY)
    c.arrow((8.45, 5.3), (8.8, 5.85), color=GREY, width=1.0)

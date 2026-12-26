"""B2, Chapter 7, fig:cit-coenzyme. Coenzyme A in three parts: the nucleotide, the arm and the SH."""

import math

from _b2_07 import FULL, GREY, PHOSPHATE, SULFUR, figure, lines, mol, page, ring, say, tint

H = 1.95


@figure("b2-07-coenzyme-a-in-parts", size=(FULL, H), kind="structure",
        alt="Coenzyme A from left to right. A large block, the nucleotide of ATP with one more phosphate: two phosphates in the chain and one at the sugar. Then a wavy line, the bendy arm. Then the end of the molecule as a structure: an amide group, two carbon atoms and the SH. The SH is ringed.")
def draw(c):
    page(c, FULL, H)
    y = 2.9
    c.rounded_rect(0.3, y - 0.55, 2.3, y + 0.55, 0.15, color="#374151", fill=tint("#374151", 0.88), width=1.1)
    say(c, 1.3, y, "adenine")
    c.polygon([(2.75, y - 0.45), (3.0, y + 0.35), (3.5, y + 0.6), (4.0, y + 0.35), (4.25, y - 0.45)], fill=tint(GREY, 0.8), color=GREY, width=1.1)
    say(c, 3.5, y - 0.05, "sugar")
    c.segment((2.3, y), (2.86, y), width=1.2)
    c.segment((3.5, y - 0.45), (3.5, y - 0.85), width=1.2)
    c.circle((3.5, y - 1.05), 0.2, fill=PHOSPHATE, color=PHOSPHATE)
    say(c, 3.85, y - 1.08, "one more phosphate", "right", PHOSPHATE)
    c.segment((4.12, y), (4.6, y), width=1.2)
    for x in (4.8, 5.4):
        c.circle((x, y), 0.2, fill=PHOSPHATE, color=PHOSPHATE)
    c.segment((5.0, y), (5.2, y), width=1.2)
    d = mol(c, "n-2-sulfanylethyl-ethanamide", 11.0, y, bond=0.72)
    x1, y1 = d.atom(1)
    n = 60
    c.path([(5.6 + (x1 - 5.6) * k / n, y + (y1 - y) * k / n + 0.32 * math.sin(6 * math.pi * k / n) * min(1, k / 8, (n - k) / 8)) for k in range(n + 1)], width=1.6)
    p, q = d.atom(6), d.atom(7)
    c.segment(tuple(p + 0.05 * (q - p)), tuple(q - 0.3 * (q - p)), color=SULFUR, width=2.4)
    ring(c, d.atom(7) + (0.12, 0), 0.42, SULFUR, 1.5)
    for a, b, t in ((0.3, 5.6, "held by the enzyme"), (5.9, 9.0, "a bendy arm"), (12.2, 13.1, "")):
        if t:
            c.path([(a, 0.85), (a, 0.7), (b, 0.7), (b, 0.85)], color="muted", width=0.9)
            say(c, (a + b) / 2, 0.35, t)
    c.arrow((12.5, 1.1), (float(d.atom(7)[0]) + 0.1, float(d.atom(7)[1]) - 0.5), color=SULFUR, width=1.2)
    lines(c, 12.0, 0.75, ["here the", "work is done"], color=SULFUR, line=0.42)

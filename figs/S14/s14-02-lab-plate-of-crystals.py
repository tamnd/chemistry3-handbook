"""S14, Chapter 2, fig:giv-lab-plate-of-crystals. The plate with two puddles, seen from above, and its note."""

import math

from _s14_02 import MARK, PAPER, STRUT, page

from chb.figlib import FULL, figure


def puddle(c, x, y):
    edge = []
    for k in range(60):
        a = 2 * math.pi * k / 60
        r = 1.0 + 0.04 * math.cos(3 * a + x) + 0.03 * math.sin(5 * a)
        edge.append((x + r * math.cos(a), y + r * math.sin(a)))
    c.path(edge, closed=True, fill="#8FB9D6", color="white", width=1.0)


@figure("s14-02-lab-plate-of-crystals", size=(FULL, 2.4), kind="apparatus",
        alt="A dark plate from above with two puddles, table salt on the left and Epsom salt on the right, 5 cm apart. Left of the plate stand two cups with their names and a spoon each. "
            "Right of it lies a note: salts, not food, with the two sides written on it.")
def lab_plate_of_crystals(c):
    page(c, FULL, 2.4)
    c.circle((6.75, 3.05), 2.95, fill="#4B5563", color="ink", width=1.4)
    c.circle((6.75, 3.05), 2.45, color="#9AA3AA", width=0.7)
    puddle(c, 5.15, 3.2)
    puddle(c, 8.35, 3.2)
    for p, q in ((6.24, 7.26), (7.26, 6.24)):
        c.arrow((p, 3.2), (q, 3.2), color="white", width=1.4)
    c.text((6.75, 3.62), STRUT + "5 cm", color="white", size="footnotesize")
    c.text((5.3, 1.72), STRUT + "table salt", color="white", size="footnotesize")
    c.text((8.15, 1.72), STRUT + "Epsom salt", color="white", size="footnotesize")
    for y, words in ((4.45, "table salt"), (1.75, "Epsom salt")):
        c.polygon([(0.5, y - 0.95), (2.3, y - 0.95), (2.55, y + 0.85), (0.25, y + 0.85)], fill="#E8F0F5", color="ink", width=1.2)
        c.polygon([(0.46, y - 0.55), (2.34, y - 0.55), (2.42, y + 0.05), (0.38, y + 0.05)], fill="#FFF4CC", color="muted", width=0.7)
        c.text((1.4, y - 0.25), STRUT + words, size="footnotesize")
        c.path([(1.7, y + 0.5), (2.75, y + 1.35)], color="#6B7280", width=3.0)
    c.polygon([(10.15, 1.3), (13.3, 1.5), (13.15, 4.9), (10.0, 4.7)], fill=PAPER, color="ink", width=1.1)
    for y, words, colour in ((4.2, "salts,", "ink"), (3.65, "not food", "ink"), (2.8, "left: table salt", MARK), (2.2, "right: Epsom salt", MARK)):
        c.text((11.65, y), STRUT + words, color=colour, size="" if colour == "ink" else "footnotesize")

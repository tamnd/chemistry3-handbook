"""P1, Chapter 6, fig:orb-stern-gerlach-setup. The parts of the experiment of 1922 from the side, and the magnet from the front."""

from _p1_06 import SHADE, page

from chb.figlib import FULL, figure, tint

SILVER = "#64748B"
STEEL = "#CBD5E1"


@figure("p1-06-stern-gerlach-setup", size=(FULL, 2.15), kind="apparatus",
        alt="From left to right: an oven with silver, two plates with a small opening, a magnet with an upper and a lower "
            "pole, and a glass plate. A beam runs from the oven through the openings. Between the poles it splits into two "
            "beams, which reach the plate at two places. On the right the magnet from the front: the upper pole has a sharp "
            "edge, the lower one a groove, and the beam runs between them.")
def setup(c):
    page(c, 13.46, 5.45)
    y = 3.0
    c.polygon([(0.3, 2.3), (1.7, 2.3), (1.7, 3.7), (0.3, 3.7)], fill="#F6D9CC", color="#B3471B", width=1.2)
    c.polygon([(0.55, 2.55), (1.35, 2.55), (1.35, 2.85), (0.55, 2.85)], fill=SILVER, color=None)
    c.segment((1.7, y - 0.07), (1.7, y + 0.07), color="white", width=2.4, layer=3)
    c.text((1.0, 3.8), "oven", pos="above", gap=2, size="footnotesize")
    for x in (2.6, 3.7):
        for a, b in ((2.2, y - 0.06), (y + 0.06, 3.8)):
            c.polygon([(x, a), (x + 0.09, a), (x + 0.09, b), (x, b)], fill="ink", color=None)
    c.text((3.2, 3.85), "openings", pos="above", gap=2, size="footnotesize")
    c.polygon([(4.5, 3.4), (7.3, 3.4), (7.3, 4.4), (4.5, 4.4)], fill=STEEL, color=SHADE, width=1.0)
    c.polygon([(4.5, 1.6), (7.3, 1.6), (7.3, 2.55), (4.5, 2.55)], fill=STEEL, color=SHADE, width=1.0)
    c.text((5.9, 3.9), "magnet", pos="center", gap=0, size="footnotesize")
    c.segment((1.72, y), (4.5, y), color=SILVER, width=1.4)
    for s in (1, -1):                       # a bend like that of a thrown stone inside the magnet, then straight on
        bend = [(4.5 + 2.8 * k / 30, y + s * 0.2 * (k / 30) ** 2) for k in range(31)]
        end = (9.1, y + s * (0.2 + 0.4 * (9.1 - 7.3) / 2.8))
        c.path([*bend, end], color=SILVER, width=1.4)
        c.circle((9.1, end[1]), 0.07, color=None, fill="ink", layer=3)
    c.polygon([(9.1, 2.0), (9.22, 2.0), (9.22, 4.0), (9.1, 4.0)], fill=tint("#1D4ED8", 0.8), color=SHADE, width=0.8)
    c.text((9.15, 4.05), "glass plate", pos="above", gap=2, size="footnotesize")
    c.text((4.7, 0.5), "from the side, inside a vacuum", pos="center", gap=0)
    x = 11.6
    c.polygon([(x - 0.95, 4.5), (x + 0.95, 4.5), (x + 0.95, 3.95), (x, 3.2), (x - 0.95, 3.95)], fill=STEEL, color=SHADE, width=1.0)
    c.polygon([(x - 0.95, 1.6), (x + 0.95, 1.6), (x + 0.95, 2.6), (x + 0.35, 2.6), (x + 0.35, 2.2), (x - 0.35, 2.2),
               (x - 0.35, 2.6), (x - 0.95, 2.6)], fill=STEEL, color=SHADE, width=1.0)
    c.polygon([(x - 0.4, 2.93), (x + 0.4, 2.93), (x + 0.4, 3.0), (x - 0.4, 3.0)], fill="ink", color=None)
    c.text((x, 0.5), "magnet, from the front", pos="center", gap=0)

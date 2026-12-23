"""A2, Chapter 2, fig:mas-lab-two-balls. The table from above with the ramp, the card, the paper and the wall of books."""

from _a2_02 import FULL, GREY, STRUT, figure, page, tint


@figure("a2-02-lab-two-balls", size=(FULL, 3.1), aspect="auto", kind="apparatus",
        alt="A table from above. At the left a low ramp of a book with a folded sheet as a rail. In the middle, at the side of the "
            "track, a hand's card with an arrow for the wind. At the right a sheet of paper with a line and marks for each "
            "centimetre, and behind it a wall of books. From the ramp to the line go two dashed paths. The path of the clay ends near "
            "zero, the path of the foil further away.")
def two_balls(c):
    page(c, FULL, 3.1)
    c.rounded_rect(0.05, 0.75, 13.41, 7.8, 0.12, color="#A08A65", width=1.2, fill="#F5EFE3")
    c.rounded_rect(0.45, 3.35, 2.85, 5.65, 0.06, color="ink", width=0.9, fill="#CBD5E1")
    c.polygon([(0.45, 4.25), (3.05, 4.25), (3.05, 4.75), (0.45, 4.75)], color="ink", width=0.8, fill="white")
    c.segment((0.45, 4.5), (3.05, 4.5), color=GREY, width=0.7)
    c.text((1.6, 6.05), STRUT + "ramp with a rail")
    c.polygon([(10.1, 1.25), (12.05, 1.25), (12.05, 7.3), (10.1, 7.3)], color="ink", width=0.8, fill="white")
    for j, (a, b) in enumerate(((1.0, 2.6), (2.65, 4.25), (4.3, 5.9), (5.95, 7.55))):
        c.rounded_rect(12.4, a, 13.05, b, 0.05, color="ink", width=0.8, fill=("#B8C4B0", "#CBB9A0", "#B4C0CE", "#C9B4BE")[j])
    line = 10.75
    c.segment((line, 1.45), (line, 7.1), color="ink", width=1.2)
    for j in range(-5, 5):
        y = 4.5 - 0.5 * j
        if 1.5 < y < 7.1:
            c.segment((line - (0.16 if j else 0.28), y), (line + (0.16 if j else 0.28), y), color="ink", width=0.9)
    c.text((line - 0.5, 4.75), STRUT + "0")
    a, b = 5.8, 7.1                                                     # in the wind the side speed grows, and then it stays

    def way(off):
        k = off / ((b - a) / 2 + line - b)
        return [(a + (b - a) * i / 12, 4.5 - k * (b - a) / 2 * (i / 12) ** 2) for i in range(13)] + [(line, 4.5 - off)]
    c.path([(3.1, 4.5), *way(0.62)], color="#7C5A3A", width=1.4, dash="dashed")
    c.path([(3.1, 4.5), *way(2.4)], color="#64748B", width=1.4, dash="dotted")
    c.circle((line, 3.88), 0.2, n=40, color="ink", width=0.8, fill="#B98A5E")
    c.path([(line + 0.21 * (1 + 0.12 * (-1) ** i) * a, 2.1 + 0.21 * (1 + 0.12 * (-1) ** i) * b) for i, (a, b) in enumerate(
        ((1, 0), (0.87, 0.5), (0.5, 0.87), (0, 1), (-0.5, 0.87), (-0.87, 0.5), (-1, 0), (-0.87, -0.5), (-0.5, -0.87), (0, -1), (0.5, -0.87), (0.87, -0.5)))],
        color="ink", width=0.8, closed=True, fill="#D3DAE2")
    c.text((line + 0.3, 3.5), STRUT + "clay", pos="right", gap=0)
    c.text((line + 0.35, 2.45), STRUT + "foil", pos="right", gap=0)
    c.rounded_rect(5.5, 6.35, 7.4, 6.5, 0.02, color="ink", width=0.9, fill="#E7D9A8")
    c.text((6.45, 6.95), STRUT + "stiff card, one stroke")
    for x in (5.8, 6.45, 7.1):
        c.arrow((x, 6.1), (x, 5.05), color=GREY, width=1.1)
    c.text((8.0, 5.6), STRUT + "wind", color="mutedtext")
    c.text((6.73, 0.35), STRUT + "expected places, not measured", color="mutedtext")
    c.text((4.7, 1.3), STRUT + "table, seen from above", color="mutedtext")
    c.text((9.5, 7.0), STRUT + "paper", color="mutedtext")

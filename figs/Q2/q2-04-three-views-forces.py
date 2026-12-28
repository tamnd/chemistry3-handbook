"""Q2, Chapter 4, fig:min-three-views. A pressed model, the forces on the atoms, and the nine slopes."""
from _q2_04 import BACK, FULL, STRUT, ball, card, figure, lines, np, num, page, pl, tint, walk, water


@figure("q2-04-three-views-forces", size=(FULL, 2.9), aspect="auto", kind="three-views",
        alt="Three pictures side by side. Left, a model of water made of three balls and two springs, pressed together between a thumb and a finger. Middle, a water molecule with long bonds, and an arrow at each atom. "
            "Right, a card with nine numbers, three for each atom.")
def views(c):
    page(c, FULL, 2.9)
    for x, words in ((2.15, "what you feel"), (6.65, "what the atoms feel"), (11.2, "what the program prints")):
        c.text((x, 7.05), STRUT + words, color="muted")
    for x in (4.25, 9.05):
        c.segment((x, 0.3), (x, 7.2), color="light", width=0.6)
    # the model in the hand: two springs, a finger above and a thumb below
    o, a, b = np.array([1.25, 3.7]), np.array([2.9, 4.65]), np.array([2.9, 2.75])
    for p in (a, b):
        u = (p - o) / np.linalg.norm(p - o)
        pl.spring(c, o + 0.42 * u, p - 0.32 * u, coils=6, width=0.26)
    ball(c, o, "O", 0.44)
    ball(c, a, "H", 0.33)
    ball(c, b, "H", 0.33)
    for y, s in ((5.0, 1), (2.4, -1)):
        c.rounded_rect(2.45, min(y, y + 0.62 * s), 4.0, max(y, y + 0.62 * s), 0.3, color="#92400E", fill="#F5D0A9", width=1.0, layer=BACK)
        c.rounded_rect(2.52, y + 0.12 * s if s > 0 else y - 0.46, 2.82, y + 0.46 if s > 0 else y - 0.12, 0.12, color="#92400E", fill="#FDF1E3", width=0.7)
    c.arrow((0.45, 5.0), (0.45, 5.9), color="#BE123C", width=1.8)
    c.arrow((0.45, 2.4), (0.45, 1.5), color="#BE123C", width=1.8)
    lines(c, 2.15, 1.0, "The angle is too small,", "and the model pushes back.", color="muted")
    # the molecule of the chapter with its forces
    w = walk("water-bent")[0]
    water(c, (6.65, 4.1), w["xyz"], scale=0.0215, forces=-w["g"], k=7.0)
    lines(c, 6.65, 1.0, "One arrow for each atom:", "a direction and a strength.", color="muted")
    # the nine numbers
    card(c, 9.3, 1.75, 13.3, 6.35, color="ink", fill=tint("#D97706", 0.92))
    for j, t in enumerate("xyz"):
        c.text((10.95 + 1.1 * j, 5.95), "$%s$" % t, pos="left", gap=0)
    for i, (s, g) in enumerate(zip(("O", "H1", "H2"), w["g"], strict=True)):
        c.text((9.45, 5.1 - 1.15 * i), STRUT + s, pos="right", gap=0)
        for j in range(3):
            c.text((11.1 + 1.1 * j, 5.1 - 1.15 * i), num(g[j] + 0.0, 3).replace("−0.000", "0.000"), pos="left", gap=0, size="footnotesize")
    lines(c, 11.3, 1.0, "Nine slopes, and", "no word about how far.", color="muted")

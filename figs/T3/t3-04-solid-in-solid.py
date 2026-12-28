"""T3, Chapter 4, fig:svt-solid-in-solid. Two solids that touch, and the new substance as a wall between them."""

from _t3 import GONE, MASS, ROUND, page, tint, words

from chb.figlib import figure


@figure("t3-04-solid-in-solid", size=(5.3, 2.6), kind="particles",
     alt="Three pictures. Two grains of different colour that lie apart. The same two grains pressed together, with a thin layer of a third colour at the contact. Two smaller pairs of broken grains with fresh faces, and more layers.")
def solids(c):
    page(c, 5.3, 2.6)
    for x, name in ((2.3, "apart: nothing"), (6.73, "a wall at the contact"), (11.16, "broken: new contacts")):
        words(c, x, 0.6, name)
    for x in (4.52, 8.95):
        c.segment((x, 0.4), (x, 6.2), color="light", width=0.8)

    def grain(pts, ink):
        c.polygon(pts, fill=tint(ink, 0.6), color=ink, width=1.0)

    left = [(-1.0, -1.1), (0.0, -1.1), (0.0, 1.0), (-0.7, 1.25), (-1.35, 0.6), (-1.4, -0.5)]
    right = [(0.0, -1.0), (0.85, -1.2), (1.4, -0.3), (1.2, 0.8), (0.5, 1.2), (0.0, 0.9)]
    x, y = 2.3, 3.7
    grain([(x - 0.4 + u, y + v) for u, v in left], MASS)
    grain([(x + 0.4 + u, y + v) for u, v in right], GONE)
    x = 6.73
    grain([(x - 0.12 + u, y + v) for u, v in left], MASS)
    grain([(x + 0.12 + u, y + v) for u, v in right], GONE)
    c.polygon([(x - 0.12, y - 1.02), (x + 0.12, y - 1.02), (x + 0.12, y + 0.92), (x - 0.12, y + 0.92)], fill=ROUND, color=ROUND, width=0.6)
    words(c, x, y + 1.85, "new", colour=ROUND)
    c.segment((x, y + 1.6), (x, y + 1.0), color=ROUND, width=0.7)
    s = 0.46
    for i in range(3):
        for k in range(3):
            u, v = 9.85 + 1.32 * i, 2.2 + 1.45 * k
            swap = (i + k) % 2
            a, b = (GONE, MASS) if swap else (MASS, GONE)
            grain([(u - 0.05 + s * p, v + s * q) for p, q in left], a)
            grain([(u + 0.05 + s * p, v + s * q) for p, q in right], b)
            c.polygon([(u - 0.05, v - 0.47), (u + 0.05, v - 0.47), (u + 0.05, v + 0.42), (u - 0.05, v + 0.42)], fill=ROUND, color=ROUND, width=0.5)

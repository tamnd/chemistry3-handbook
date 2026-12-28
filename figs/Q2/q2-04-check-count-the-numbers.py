"""Q2, Chapter 4, fig:min-check-count. Atoms, coordinates and free numbers, with four empty boxes."""
from _q2_04 import FULL, STRUT, card, figure, lines, page


@figure("q2-04-check-count-the-numbers", size=(FULL, 1.9), kind="drawing",
        alt="A table with the columns molecule, atoms, coordinates, shifts and turns, and free numbers. Water: 3, 9, 6, 3. Ammonia: 4, 12, 6, and an empty box. Carbon dioxide, straight: 3, 9, and two empty boxes. Butane: 14, 42, 6, and an empty box.")
def drawing(c):
    page(c, FULL, 1.9)
    xs, y, h = (0.3, 6.1, 8.3, 10.6, 12.6), 4.35, 0.74
    lines(c, xs[0], y, "molecule", pos="right", color="muted")
    for x, w in zip(xs[1:], ("atoms", "coordinates", "shifts, turns", "free"), strict=True):
        lines(c, x, y, w, color="muted")
    c.segment((0.2, y - 0.38), (13.2, y - 0.38), color="muted", width=0.7)
    for i, r in enumerate((("water", 3, 9, 6, 3), ("ammonia", 4, 12, 6, None), ("carbon dioxide, a straight molecule", 3, 9, None, None), ("butane", 14, 42, 6, None))):
        v = y - 0.85 - h * i
        lines(c, xs[0], v, r[0], pos="right")
        for x, w in zip(xs[1:], r[1:], strict=True):
            if w is None:
                card(c, x - 0.42, v - 0.27, x + 0.42, v + 0.27, color="ink", r=0.05)
            else:
                c.text((x, v), STRUT + str(w), gap=0)

"""E1, Chapter 2, fig:hai-rinse. What is left on a hair after a wash and after a conditioner, with each rinse."""

from _e1 import MINUS, PLUS, page, surfactant, water
from _e1_02 import STRUT, ground

from chb.figlib import FULL, figure

W = 3.5
LEFT = {-1: (9, 3, 0), 1: (13, 9, 8)}                    # molecules that are drawn: before a rinse, after one, after two
FREE = ((0.45, 1.75, 40), (1.2, 1.75, 50), (2.1, 1.75, 60), (2.85, 1.75, 45), (2.95, 1.0, 60), (0.6, 0.75, 95), (1.6, 0.65, 70), (2.35, 0.75, 75), (0.95, 1.2, 35))


@figure("e1-02-rinse-and-see", size=(FULL, 2.75), kind="particles",
        alt="Two rows with three pictures of the surface of a hair. In the upper row the heads carry a minus: nine molecules before the rinse, three after one rinse, "
            "none after two. In the lower row they carry a plus: thirteen before, nine after one rinse and eight after two, all of them on the hair.")
def rinse(c):
    page(c, FULL, 2.75)
    for r, (charge, words, colour) in enumerate(((-1, ("minus", "head"), MINUS), (1, ("plus", "head"), PLUS))):
        y = 3.75 - 2.95 * r
        for j, w in enumerate(words):
            c.text((0.1, y + 1.4 - 0.45 * j), STRUT + w, pos="right", gap=0, color=colour)
        for k in range(3):
            x = 1.4 + (W + 0.62) * k
            water(c, x, y, x + W, y + 2.7, skin=False)
            ground(c, x, x + W, y, y + 0.36, step=0.875, lift=0.07, plate=0.08)
            n = LEFT[charge][k]
            on = min(8, n) if charge > 0 else 0
            for j in range(on):
                surfactant(c, (x + 0.24 + 0.432 * j, y + 0.58), 90 + (7 if j % 2 else -6), charge=charge, length=0.6, r=0.13, bend=8)
            for u, v, a in FREE[:n - on] if charge < 0 else [((0.3, 1.0, 1.7, 2.4, 2.9)[j], (1.75, 2.05, 1.75, 2.05, 1.7)[j], 15) for j in range(n - on)]:
                surfactant(c, (x + u, y + v), a, charge=charge, length=0.6, r=0.13, bend=8)
            if k < 2:
                c.arrow((x + W + 0.08, y + 1.4), (x + W + 0.54, y + 1.4), color="ink", width=1.2)
    for k, w in enumerate(("before the rinse", "after one rinse", "after two")):
        c.text((1.4 + (W + 0.62) * k + W / 2, 0.38), STRUT + w)

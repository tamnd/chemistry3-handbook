"""O1, Chapter 1, fig:car-match-shelf. What a flame gives: a few molecules get over the hill, and their heat lifts the next ones."""

import numpy as np
from _o1_01 import CENTRE, GREY, OUT, STRUT, page

from chb.figlib import FULL, figure

COLOURS = "real"
W = 4.3


def height(x):
    if x < 1.7:
        return 2.7
    if x < 2.4:
        return 2.7 + 1.1 * (1 - np.cos(np.pi * (x - 1.7) / 0.7)) / 2
    if x < 3.3:
        return 1.5 + 2.3 * (1 + np.cos(np.pi * (x - 2.4) / 0.9)) / 2
    return 1.5


def flame(c, x, y, s=1.0):
    t = np.linspace(0, 2 * np.pi, 60)
    for k, colour in ((1.0, "#F59E0B"), (0.55, "#FDE68A")):
        c.polygon([(x + s * k * 0.2 * np.sin(u) * (1 - 0.55 * max(0.0, np.cos(u))), y + s * k * 0.36 * np.cos(u)) for u in t], fill=colour, color=None)


@figure("o1-01-match-and-shelf", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="Three times the same path with a shelf, a hill and a valley. Left, all dots lie on the shelf. Middle, a match burns under the shelf, two dots "
            "fly over the hill and one lies in the valley. Right, there is no match. Many dots lie in the valley, and wavy arrows of heat go from the valley back to the dots on the shelf.")
def match(c):
    page(c, FULL, 2.05)
    for k, words in enumerate(("at room temperature", "a match makes one place hot", "the fire feeds itself")):
        x0 = 0.15 + 4.5 * k
        pts = [(x0 + u, height(u)) for u in np.linspace(0, W - 0.1, 120)]
        c.polygon([*pts, (x0 + W - 0.1, 0.75), (x0, 0.75)], fill="#EEF2F1", color=None)
        c.path(pts, color=CENTRE, width=1.6)
        c.text((x0 + W / 2, 0.38), STRUT + words)
        shelf = {0: 7, 1: 5, 2: 3}[k]
        spots = [(0.2 + 0.22 * j, 2.8) for j in range(7)] if k == 0 else [(0.2 + 0.22 * j, 2.8) for j in range(shelf)]
        air = {0: [], 1: [(1.75, 3.3), (2.4, 4.05)], 2: [(1.3, 3.35), (1.85, 3.75), (2.45, 4.1), (2.95, 3.3)]}[k]
        low = {0: [], 1: [(3.6, 1.6)], 2: [(3.4 + 0.2 * j, 1.6) for j in range(4)] + [(3.5 + 0.2 * j, 1.77) for j in range(3)]}[k]
        for x, y in spots:
            c.circle((x0 + x, y), 0.09, n=20, fill=GREY, color="white", width=0.4)
        for x, y in air:
            c.circle((x0 + x, y), 0.09, n=20, fill=OUT, color="white", width=0.4)
        for x, y in low:
            c.circle((x0 + x, y), 0.09, n=20, fill=CENTRE, color="white", width=0.4)
        if k == 1:
            flame(c, x0 + 0.95, 2.05)
            c.segment((x0 + 0.95, 1.72), (x0 + 0.62, 1.05), color="#A16207", width=2.6)
            c.circle((x0 + 0.94, 1.71), 0.08, n=20, fill="#7F1D1D", color=None)
        if k == 2:
            for j in range(3):
                y = 1.28 + 0.36 * j
                xs = np.linspace(2.75 - 0.1 * j, 0.95 - 0.2 * j, 60)
                wave = [(x0 + u, y + 0.05 * np.sin(14 * u)) for u in xs]
                c.path(wave, color="#DC2626", width=1.1)
                c.arrow(wave[-1], (wave[-1][0] - 0.22, y + 0.12), color="#DC2626", width=1.1)
            c.text((x0 + 3.45, 2.25), STRUT + "heat", color="#B91C1C")

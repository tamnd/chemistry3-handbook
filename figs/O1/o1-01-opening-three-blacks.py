"""O1, Chapter 1, fig:car-opening. Three burnt things of the kitchen and the table, and a line of a pencil under them."""

import numpy as np
from _o1_01 import STRUT, page

from chb.figlib import FULL, figure, photo

COLOURS = "real"


@figure("o1-01-opening-three-blacks", size=(FULL, 2.5), aspect="auto", kind="photograph",
        alt="Three photographs side by side: popcorn with many black pieces, a sweet potato burnt black, and three burnt matches with "
            "black heads. Under them a pencil has drawn a long dark grey line.")
def opening(c):
    page(c, FULL, 2.5)
    x = 0.12
    photo.show(c, photo.read("photos/burnt-popcorn"), width=4.25, at=(x, 6.25), bar=False, credit=False)
    photo.show(c, photo.read("photos/burnt-sweet-potato"), width=4.25, at=(x + 4.48, 6.25), bar=False, credit=False)
    photo.show(c, photo.read("photos/burnt-matches"), width=4.25, at=(x + 8.96, 6.25), bar=False, credit=False)
    for k, name in enumerate(("Janz, CC BY-SA 2.5", "Taunton205, CC BY 4.0", "A. Margarian, CC BY-SA 4.0")):
        c.text((x + 4.48 * k, 1.72), STRUT + name, pos="right", gap=0, color="mutedtext", size="footnotesize")
    rng = np.random.default_rng(4)
    t = np.linspace(0.5, 9.4, 150)
    for k in range(9):
        y = 0.72 + 0.07 * np.sin(1.1 * t) + 0.012 * (k - 4) + rng.normal(0, 0.008, len(t))
        c.path(list(zip(t, y, strict=True)), color=("#52525B", "#3F3F46", "#71717A")[k % 3], width=0.8)
    u, v = np.array([0.9925, 0.122]) * 0.92, np.array([-0.122, 0.9925]) * 0.17
    p = np.array([t[-1], y[-1]])

    def at(a, b):
        return tuple(p + a * u + b * v)

    c.polygon([at(0.75, -1), at(3.6, -1), at(3.6, 1), at(0.75, 1)], fill="#D9A441", color="#1E293B", width=0.7)
    c.polygon([at(0.75, -0.35), at(3.6, -0.35), at(3.6, 0.35), at(0.75, 0.35)], fill="#E8BE6A", color=None)
    c.polygon([at(0, 0), at(0.75, -1), at(0.75, 1)], fill="#E7CFA6", color="#1E293B", width=0.7)
    c.polygon([at(0, 0), at(0.27, -0.36), at(0.27, 0.36)], fill="#3F3F46", color="#3F3F46", width=0.5)

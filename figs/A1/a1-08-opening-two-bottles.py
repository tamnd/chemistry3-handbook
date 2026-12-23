"""A1, Chapter 8, fig:rdx-opening. Two bottles from one river, above and below a town, after the same two liquids. The colours are about real."""

import numpy as np
from _a1_08 import CREAM, RUST, STRUT, W, bottle, flakes, lines, page

from chb.figlib import FULL, figure

COLOURS = "real"
H = 2.75


@figure("a1-08-opening-two-bottles", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A river runs from left to right past a town. A bottle on the left, from above the town, holds brown flakes. A bottle on the right, from below the town, "
            "holds flakes that are nearly white. Both bottles are closed and full to the stopper.")
def opening(c):
    page(c, FULL, H)
    t = np.linspace(0, 1, 60)
    x, y = 4.0 + 5.46 * t, 3.55 + 0.5 * np.sin(6.0 * t) - 0.5 * t
    c.polygon([*zip(x, y + 0.27, strict=True), *zip(x[::-1], y[::-1] - 0.27, strict=True)], fill="#BFDCEB", color=None, layer=0)
    c.arrow((x[8], y[8]), (x[18], y[18]), color="#3F7391", width=1.1)
    c.arrow((x[42], y[42]), (x[52], y[52]), color="#3F7391", width=1.1)
    for k, (h, w) in enumerate(((0.75, 0.42), (1.15, 0.46), (0.9, 0.42), (0.65, 0.4))):
        a = 5.85 + 0.5 * k
        c.polygon([(a, 4.55), (a + w, 4.55), (a + w, 4.55 + h), (a + w / 2, 4.85 + h), (a, 4.55 + h)], fill="#D9C7A8", color="#7A5A2E", width=0.8)
    c.text((6.8, 6.35), STRUT + "town")
    c.text((6.73, 2.2), STRUT + "one river", color="#3F7391")
    for x0, colour, edge, words, at in ((2.0, RUST, "#3E240F", ("from above the town",), 6), (11.46, CREAM, "#A8987A", ("from below the town",), 54)):
        bottle(c, x0, 1.0, 2.55, "#EFEDE6" if colour == CREAM else "#EAE3D8")
        flakes(c, x0, 1.0, 2.55, colour, edge, n=150, high=1.0, seed=5, size=0.045, sunk=0.5)
        lines(c, x0, 0.45, words)
        c.circle((x[at], y[at]), 0.09, n=24, fill="ink", color="white", width=0.6)
        c.segment((x[at], y[at]), (x0 + (1.55 if x0 < 6 else -1.55), 3.3), color="muted", width=0.8, dash="dashed")
    assert W > 13

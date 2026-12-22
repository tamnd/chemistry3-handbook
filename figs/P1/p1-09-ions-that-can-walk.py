"""P1, Chapter 9, fig:bon-ions-that-can-walk. Salt as a solid, as a melt and in water, each between two plates of a circuit."""

import numpy as np
from _p1_09 import PULL, PUSH, anion, cation, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("p1-09-ions-that-can-walk", size=(FULL, 2.7), panels=3, kind="particles",
        alt="Three boxes with ions between two plates, each with a cell and a lamp above. Solid salt: the ions stand in "
            "rows and no arrow is there; the lamp is dark. Melted salt: the ions lie in disorder, close together; "
            "sodium ions move to the negative plate and chloride ions to the positive one; the lamp is lit. Salt in "
            "water: few ions, far apart, move in the same way; the lamp is lit.")
def ions_that_can_walk(*panels):
    names = ("solid salt", "melted salt, above 801 °C", "salt in water")
    for i, (c, words) in enumerate(zip(panels, names, strict=True)):
        c.caption = words
        c.view(-0.6, 8.6, -0.3, 10.2)
        c.polygon([(0, 0), (8, 0), (8, 5.6), (0, 5.6)], fill=tint("#7FB7E6", 0.75) if i == 2 else "white", width=0.7, color="muted")
        for x, sign in ((0, "-"), (8, "+")):
            c.segment((x, 0), (x, 6.2), width=3.0)
            c.label((x + (0.55 if x == 0 else -0.55), 6.15), sign, pos="center")
        c.path([(0, 6.2), (0, 8.4), (2.0, 8.4)], width=0.9)
        c.path([(8, 6.2), (8, 8.4), (6.0, 8.4)], width=0.9)
        ph.battery(c, (2.0, 8.4), (3.4, 8.4), size=0.4, plate=0.75)
        c.path([(3.4, 8.4), (4.4, 8.4)], width=0.9)
        if i:
            c.circle((5.2, 8.4), 0.8, fill="#FFD84D", width=1.0)
            for k in range(8):
                u = np.array([np.cos(k * np.pi / 4), np.sin(k * np.pi / 4)])
                c.segment((5.2, 8.4) + 1.0 * u, (5.2, 8.4) + 1.35 * u, color="#C99700", width=1.2)
        else:
            c.circle((5.2, 8.4), 0.8, fill="#9AA3AA", width=1.0)
        if i == 0:
            for x in range(6):
                for y in range(4):
                    (anion if (x + y) % 2 else cation)(c, 0.95 + 1.22 * x, 0.85 + 1.22 * y, r=0.62 if (x + y) % 2 else 0.44, show="none")
            continue
        n = 9 if i == 1 else 3
        spots = place([0.62] * n + [0.44] * n, seed=4 + i)
        for k, (x, y) in enumerate(spots):
            minus = k < n
            (anion if minus else cation)(c, x, y, r=0.62 if minus else 0.44, show="none")
            s, r = (1, 0.62) if minus else (-1, 0.44)
            if free(spots, k, s, r, n):
                c.arrow((x + s * r, y), (x + s * (r + 0.95), y), color=PUSH if minus else PULL, width=1.5)


def free(spots, k, s, r, n):
    """No other ion lies in the way of the arrow of the ion k."""
    x, y = spots[k]
    return all(abs(q[1] - y) > (0.62 if j < n else 0.44) + 0.08 or not 0 < s * (q[0] - x) < r + 1.6
               for j, q in enumerate(spots) if j != k)


def place(radii, seed):
    """Places without overlap in the box, with room for an arrow at the two sides."""
    rng, out = np.random.default_rng(seed), []
    for r in radii:
        while True:
            p = rng.uniform((0.8 if r > 0.5 else 1.7, r + 0.12), (6.2 if r > 0.5 else 7.4, 5.5 - r))
            if all(np.hypot(*(p - q)) > r + s + 0.1 for q, s in out):
                out.append((p, r))
                break
    return [p for p, _ in out]

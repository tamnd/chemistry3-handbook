"""B1, Chapter 8, fig:mmk-in-the-pocket. Twelve pockets at the start of the run with 83 mmol/L and after four fifths of the sugar."""

import math

import numpy as np
from _b1 import page
from _b1_08 import BRAKE, KM, RMAX, enzyme, grid, guest, pane, say, scatter
from _b1_numbers import AUTHORS_1913
from chb.figlib import FULL, figure

S0, R = 83.0, 0.44


def shares(x):
    """Pockets that are empty, with sucrose, with glucose, with fructose, of twelve, when the share x has reacted."""
    s, p = S0 * (1 - x), S0 * x
    parts = (1, s / KM, p / AUTHORS_1913["glucose"], p / AUTHORS_1913["fructose"])
    return [12 * q / sum(parts) for q in parts]


@figure("b1-08-products-in-the-pocket", size=(FULL, 2.45), kind="particles",
        alt="Two boxes with twelve enzymes. At the start ten pockets hold a sucrose and two are empty, and many sucroses swim around. Late, three hold sucrose, two glucose, four "
            "fructose and three are empty, and single sugars swim around with few sucroses.")
def draw(c):
    page(c, FULL, 2.45)
    rng = np.random.default_rng(5)
    w, h = 6.2, 4.1
    late = 0.8
    minutes = (late * S0 * (1 - KM * BRAKE) - KM * (1 + BRAKE * S0) * math.log(1 - late)) / RMAX
    for k, (x, words) in enumerate(((0.0, "at the start"), (late, f"after {minutes:.0f} minutes, 80 percent split"))):
        n = [round(v) for v in shares(x)]
        assert sum(n) == 12 and n == [[2, 10, 0, 0], [3, 3, 2, 4]][k]
        a, y = 0.2 + k * (w + 0.65), 1.15
        pane(c, a, y, w, h)
        spots = grid(12, a + 0.05, y + 0.05, a + w - 0.05, y + h - 0.05, 4, 3 + k, 0.09)
        kinds = [None] * n[0] + ["S"] * n[1] + ["G"] * n[2] + ["F"] * n[3]
        for i, (p, q) in zip(rng.permutation(12), spots):
            enzyme(c, p, q, R, float(rng.uniform(0, 360)), kinds[i], k=0.45 if kinds[i] == "S" else 0.82)
        free = ["S"] * round(S0 * (1 - x) / 8.3) + ["G", "F"] * round(S0 * x / 8.3)
        for kind, (p, q) in zip(free, scatter(len(free), a + 0.2, y + 0.2, a + w - 0.2, y + h - 0.2, 0.32, 9 + k, [(p, q, R + 0.2) for p, q in spots])):
            guest(c, p, q, R, kind, float(rng.uniform(0, 360)))
        say(c, (a + w / 2, y + h), words, "above", gap=3)
        for i, (kind, word) in enumerate((("S", "sucrose"), ("G", "glucose"), ("F", "fructose"))):
            if k == 0:
                guest(c, 2.6 + 3.3 * i, 0.55, 0.55, kind, 0)
                say(c, (2.9 + 3.3 * i, 0.55), word, gap=5)

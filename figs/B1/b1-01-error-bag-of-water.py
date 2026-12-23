"""B1, Chapter 1, fig:cel-error-bag. The wrong picture of a cell beside a true square of its inside, with the gap between neighbours for
ten times fewer proteins and for the true number."""

import numpy as np
from _b1 import DNA, STRUT, blob, cross, hook, page
from _b1_01 import ACROSS, COUNT, SIDE, bar, crowd, square_50

from chb.figlib import FULL, figure

GAP = (0.9e9 / COUNT["protein"]) ** (1 / 3) - ACROSS
FEW = (0.9e9 / (COUNT["protein"] / 10)) ** (1 / 3) - ACROSS
assert abs(GAP - 2.45) < 0.03 and abs(FEW - 10) < 0.3
S = 4.2 / SIDE


@figure("b1-01-error-bag-of-water", size=(FULL, 2.6), kind="drawing",
        alt="Left, with a cross: a cell as a skin full of plain water with five small shapes and one thread in it. Below stands: 300,000 proteins, 10 nm from one to the next. Right, with a hook: a square of 50 nm, crowded with proteins, a ribosome and dots of water in all gaps. Below stands: 3 million proteins, 2.5 nm from one to the next.")
def f(c):
    page(c, FULL, 2.6)
    x, y = 3.1, 3.55
    t = np.linspace(0, 2 * np.pi, 120, endpoint=False)
    for d, fill in ((0.0, "#FFFFFF"), (0.14, "#DCEBF7")):          # the skin as two lines
        c.polygon([(x + (2.75 - d) * np.sign(np.cos(a)) * abs(np.cos(a)) ** 0.7, y + (1.75 - d) * np.sign(np.sin(a)) * abs(np.sin(a)) ** 0.7) for a in t],
                  fill=fill, color="ink", width=0.9)
    for k, (a, b) in enumerate(((-1.7, 0.8), (-1.3, -0.95), (0.3, 1.0), (1.6, 0.35), (1.1, -0.95))):
        blob(c, x + a, y + b, 0.24, seed=k + 3)
    u = np.linspace(0, 1, 60)
    c.path([(x - 0.9 + 1.5 * a, y - 0.05 + 0.22 * np.sin(14 * a)) for a in u], color=DNA, width=1.4)
    small, big = square_50()
    x1, y1 = 8.0, 1.5
    crowd(c, x1, y1, S, SIDE, small, big)
    bar(c, x1 + 4.35, y1 + 0.12, 10 * S, "")
    c.text((x1 + 4.35 + 5 * S, y1 + 0.42), STRUT + "10 nm")
    for m, title, mark, one, two in ((x, "a bag of water", cross, "300,000 proteins", "10 nm from one to the next"),
                                     (x1 + 2.1, "a crowd that is wet", hook, "3 million proteins", "2.5 nm from one to the next")):
        c.text((m, 6.2), STRUT + title)
        mark(c, m - 2.0, 6.2)
        c.text((m, 0.95), STRUT + one)
        c.text((m, 0.45), STRUT + two)

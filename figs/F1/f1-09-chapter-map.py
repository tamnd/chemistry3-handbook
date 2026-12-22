"""F1, Chapter 9, fig:eig-chapter-map. One question to four tables, and what the eigenvalue means in each."""

import numpy as np

from _f1_09 import CHAIN, KEEP, M, OTHER, SWAP, matrix, walk

from chb.figlib import FULL, figure

assert np.allclose(M @ SWAP, 0.69 * SWAP) and np.allclose(CHAIN[:2, :2] @ (3, -4), -0.2 * np.array((3, -4)))
assert np.allclose(walk((11, 20), 1)[1], (11, 20))
# heading, the table, the two arrows that stay, and three lines of words
MAPS = (("steps", (("0.80", "0.11"), ("0.20", "0.89")), ((11, 20), (1, -1)), ("a factor", "1: at rest", "0.69: fades")),
        ("springs", (("a", "−b"), ("−b", "a")), ((1, 1), (1, -1)), ("the square of", "a frequency", "Read the root.")),
        ("rates", (("−0.20", "0"), ("0.20", "−0.050")), ((0, 1), (3, -4)), ("minus a rate", "−0.20: dies first", "−0.050: dies last")),
        ("levels", (("E₀", "β"), ("β", "E₀")), ((1, 1), (1, -1)), ("an energy", "Where are the", "electrons?")))


@figure("f1-09-chapter-map", size=(FULL, 2.9), kind="drawing",
        alt="Four tables with the two directions that each of them keeps. Steps, 0.80, 0.11, 0.20, 0.89: the eigenvalue is a factor, 1 at rest and "
            "0.69 for the part that fades. Springs, a and minus b: the square of a frequency. Rates, minus 0.20, 0, 0.20, minus 0.050: "
            "minus a rate, and the part with minus 0.20 dies first, the part with minus 0.050 last. Levels, E and beta: an energy, and where are the electrons? The "
            "two directions stand at a right angle for the springs and for the levels only.")
def chapter_map(c):
    for i, (head, rows, arrows, words) in enumerate(MAPS):
        x = 5.4 * i
        c.text((x, 5.2), head, pos="center", gap=0)
        matrix(c, (x, 3.9), rows, ("ink", "ink"), dx=1.75 if i % 2 == 0 else 1.1, dy=0.85)
        for v, k in zip(arrows, (KEEP, OTHER), strict=True):
            u = np.array(v) / np.hypot(*v) * 1.25
            c.path([tuple(-1.1 * u + (x, 1.0)), tuple(1.1 * u + (x, 1.0))], color="light", width=0.8)
            c.arrow((x, 1.0), tuple(u + (x, 1.0)), color=k, width=2.0)
        for j, w in enumerate(words):
            c.text((x, -1.2 - 0.85 * j), w, pos="center", gap=0)
    c.view(-2.3, 18.5, -3.3, 5.6)

"""P2, Chapter 4, fig:why-misconception-disorder. The same 16 particles at three moments: rows, scattered, a cross."""

import random

from _p2_04 import SURR  # noqa: F401  (the checks of the numbers)

from chb.figlib import BACK, FULL, figure

N, PARTICLES = 8, 16


def scattered(seed=7):
    """Sixteen places by chance, taken again until each half of the box has eight, as most moments nearly have."""
    rnd = random.Random(seed)
    while True:
        out = rnd.sample([(i, j) for i in range(N) for j in range(N)], PARTICLES)
        if sum(i < N / 2 for i, _ in out) == 8 and sum(j < N / 2 for _, j in out) == 8:
            return out


@figure("p2-04-misconception-disorder", size=(FULL, 2.0), kind="particles",
        alt="Three boxes, each with 8 by 8 places and 16 particles. In A the particles stand in four rows of four with equal gaps. In "
            "B they are scattered by chance. In C they stand on the two diagonals and make a cross.")
def misconception_disorder(c):
    rows = [(2 * i, 2 * j) for i in range(4) for j in range(4)]
    cross = [(i, i) for i in range(N)] + [(i, N - 1 - i) for i in range(N)]
    for k, (word, spots) in enumerate((("A", rows), ("B", scattered()), ("C", cross))):
        assert len(set(spots)) == PARTICLES
        x0 = 9.8 * k
        for i in range(N + 1):
            edge = i in (0, N)
            c.segment((x0 + i, 0), (x0 + i, N), color="ink" if edge else "light", width=0.9 if edge else 0.4, layer=BACK)
            c.segment((x0, i), (x0 + N, i), color="ink" if edge else "light", width=0.9 if edge else 0.4, layer=BACK)
        for i, j in spots:
            c.circle((x0 + i + 0.5, j + 0.5), 0.33, color="accent", fill="accent")
        c.text((x0 + N / 2, N + 0.75), word, pos="center")

"""S14, Chapter 7, fig:rng-foretells-four. Two equal marks on a ring with fixed double bonds give four forms."""

import itertools

from _s14 import page
from _s14_07 import RED, ring

from chb.figlib import FULL, figure

FORMS = (((1, 2), "double line"), ((1, 6), "single line"), ((1, 3), "one between"), ((1, 4), "across"))


def alike(p, q):
    """Turn by two places, or flip so that side 1 stays: then each double line falls on a double line."""
    moves = [lambda k, s=s: (k - 1 + s) % 6 + 1 for s in (0, 2, 4)]
    moves += [lambda k, s=s: (2 - k + s) % 6 + 1 for s in (0, 2, 4)]
    return any({m(k) for k in p} == set(q) for m in moves)


assert not any(alike(p[0], q[0]) for p, q in itertools.combinations(FORMS, 2))
assert all(any(alike(pair, f) for f, _ in FORMS) for pair in itertools.combinations(range(1, 7), 2))


@figure("s14-07-drawing-foretells-four", size=(FULL, 1.6), kind="structure",
        alt="Four rings of six with three double lines at fixed places and two dark marks each. In the first ring a double line joins the marks, and in "
            "the second one a single line joins them. In the third ring one corner is between the marks, and in the fourth one they are across.")
def foretells(c):
    page(c, FULL, 1.6)
    for k, ((a, b), word) in enumerate(FORMS):
        x = 1.75 + 3.32 * k
        p = ring(c, (x, 2.45), 1.1, double="a")
        if k < 2:
            m, u = (p[a - 1] + p[b - 1]) / 2, p[b - 1] - p[a - 1]
            c.segment(m - 0.32 * u, m + 0.32 * u, color=RED, width=3.4)
        ring(c, (x, 2.45), 1.1, marks={a: "dark", b: "dark"})
        c.text((x, 0.5), word, size="small", color=RED if k < 2 else "ink")

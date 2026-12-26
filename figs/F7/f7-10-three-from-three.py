"""F7, Chapter 10, fig:cmb-three-from-three. The three combinations of the hydrogen atoms of ammonia, in space."""

import math

from _f7_10 import HYDROGEN, atom, bond, page, paint, row, s_cloud

from chb.figlib import FULL, figure

WAYS = [("A1", (1, 1, 1), "s_1 + s_2 + s_3"), ("E", (2, -1, -1), "2s_1 - s_2 - s_3"), ("E", (0, 1, -1), "s_2 - s_3")]
UNDER = {(1, 1, 1): 3, (2, -1, -1): 6, (0, 1, -1): 2}


@figure("f7-10-three-from-three", size=(FULL, 1.95), kind="orbital",
        alt="Three pictures of ammonia in space with balls on the hydrogen atoms. In a1 all three balls are equal and have plus. In the first member of e the ball on atom 1 is large and has plus, and the two others are smaller and have minus. In the second member atom 1 has nothing, atom 2 has plus and atom 3 has minus.")
def three(c):
    page(c, FULL, 1.95)
    for k, (name, values, words) in enumerate(WAYS):
        assert sum(x * x for x in values) == UNDER[values]
        v = (-88, 32, 1.25, (2.2 + 4.55 * k, 3.45))
        parts = atom(c, v, (0, 0, 0), "N", lift=9, off=(-0.27, 0.27))
        for p, x in zip(HYDROGEN, values, strict=True):
            parts += bond(c, v, (0, 0, 0), p, lift=-0.4) + atom(c, v, p, lift=9)
            if x:
                parts += s_cloud(c, v, p, 0.75 * abs(x) / math.sqrt(UNDER[values]), 1 if x > 0 else -1, size="small")
        paint(parts)
        c.label((v[3][0], 1.05), row(name, small=True), pos="center")
        c.label((v[3][0], 0.4), words, pos="center", size="small")

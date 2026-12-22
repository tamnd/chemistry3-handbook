"""F1, Chapter 9, fig:eig-split-a-start. The start (5, 1) and its shadows on two directions, at a right angle and not."""

import numpy as np

from _f1_09 import FAST, FIRST, KEEP, OTHER

from chb.figlib import FULL, figure

S = np.array((5, 1))


def shadow(v):
    v = np.array(v, float)
    return (v @ S) / (v @ v) * v


assert np.allclose(shadow((1, 1)), (3, 3)) and np.allclose(shadow((1, -1)), (2, -2)) and np.allclose(shadow((1, 1)) + shadow((1, -1)), S)
assert np.allclose(shadow((3, -4)), (1.32, -1.76)) and np.allclose(shadow((0, 1)), (0, 1))


@figure("f1-09-split-a-start", size=(FULL, 2.6), panels=2, kind="drawing",
        alt="Left: a blue arrow to 5, 1. A green arrow goes from zero to 3, 3 and a violet one to 2, minus 2, and dashed lines from the "
            "tip of the blue arrow meet both at a right angle. The four points form a rectangle. Right: the shadows on the upright "
            "direction, 0, 1, and on the direction 3, minus 4, at 1.32, minus 1.76. Their sum is at 1.32, minus 0.76, far from the start.")
def split_a_start(*cs):
    for c, pair, inks, words in zip(cs, (((1, 1), (1, -1)), ((0, 1), (3, -4))), ((KEEP, OTHER), (KEEP, FAST)),
                                    ("the shadows give the start", "the shadows do not give it"), strict=True):
        c.fixed = 0.77
        c.grid(-1, 6, -3, 4, step=1, color="light")
        for v, k in zip(pair, inks, strict=True):
            u, p = np.array(v) / np.linalg.norm(v), shadow(v)
            a, b = (-1.2, 4.6) if u[0] and v[0] == 1 else ((-3.0, 3.9) if v == (0, 1) else (-1.2, 3.7))
            c.path([tuple(a * u), tuple(b * u)], color=k, width=0.8, dash="dotted")
            c.path([tuple(S), tuple(p)], color="muted", width=1.0, dash="dashed")
            c.arrow((0, 0), tuple(p), color=k, width=2.4)
        c.arrow((0, 0), tuple(S), color=FIRST, width=2.0)
        c.text((5.1, 1.0), "(5, 1)", pos="right", gap=0, color=FIRST)
        if pair[0] == (1, 1):
            c.text((2.75, 3.35), "(3, 3)", pos="center", gap=0, color=KEEP)
            c.text((1.75, -2.45), "(2, −2)", pos="center", gap=0, color=OTHER)
        else:
            q = shadow(pair[0]) + shadow(pair[1])
            c.point(tuple(q), color="ink", r=2.6)
            c.text((q[0] + 0.15, q[1] - 0.05), "sum", pos="right", gap=0)
        c.view(-1.6, 6.6, -3.2, 4.2)
        c.caption = words

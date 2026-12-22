"""F1, Chapter 8, fig:vec-pythagoras-twice. The length of an arrow in a box as two right triangles."""

import itertools

from _f1_08 import FIRST, SECOND, SUM

from chb.figlib import WIDE, figure, tint


def page(p):
    x, y, z = p                                            # x to the right, y away from the eye, z up
    return x + 0.55 * y, 0.38 * y + z


@figure("f1-08-pythagoras-twice", size=(WIDE, 2.5), kind="drawing",
        alt="A box with an arrow from its front lower left corner to its back upper right corner. On the floor the edges a one and a "
            "two and the diagonal s make a right triangle. The diagonal s, the upright edge a three and the arrow make a second right "
            "triangle.")
def pythagoras_twice(c):
    c.fixed = 1.0
    a1, a2, a3 = 5.0, 3.6, 3.0
    o, p, q, r = (page(v) for v in ((0, 0, 0), (a1, 0, 0), (a1, a2, 0), (a1, a2, a3)))
    c.polygon([o, p, q], fill=tint(FIRST, 0.75), color="none", width=0)
    c.polygon([o, q, r], fill=tint(SECOND, 0.75), color="none", width=0)
    for u, v in itertools.combinations(list(itertools.product((0, a1), (0, a2), (0, a3))), 2):
        if sum(i != j for i, j in zip(u, v, strict=True)) == 1:
            behind = u[0] == v[0] == 0 and (u[1], v[1]) != (0, 0) and u[2] == v[2] == 0 or (u[:2] == v[:2] == (0, a2)) or (
                u[1] == v[1] == a2 and u[2] == v[2] == 0)
            c.segment(page(u), page(v), color="muted", width=0.8, dash="dashed" if behind else "solid")
    c.segment(o, p, width=1.4)
    c.segment(p, q, width=1.4)
    c.segment(q, r, width=1.4)
    c.segment(o, q, color=FIRST, width=1.6)
    c.arrow(o, r, color=SUM, width=2.0)
    c.right_angle(p, o, q)
    c.right_angle(q, o, r)
    c.label(((o[0] + p[0]) / 2, 0), "a_1", pos="below", gap=3)
    c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), "a_2", pos="below right", gap=3)
    c.label((q[0], (q[1] + r[1]) / 2), "a_3", pos="right", gap=4)
    c.label((0.5 * q[0], 0.5 * q[1]), "s", pos="below", gap=4, color=FIRST)
    c.label((0.5 * r[0], 0.5 * r[1]), "a", pos="above left", gap=3, color=SUM)

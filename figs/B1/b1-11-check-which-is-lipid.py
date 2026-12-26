"""B1, Chapter 11, fig:lip-which-is-lipid. Four molecules: a wax ester, a phospholipid, glucose and a fat."""

from _b1 import page
from _b1_11 import INK, Bare, Phospholipid, group, panel, stop, tag, twin, zigzag
from chb.figlib import FULL, figure

H = 3.15


@figure("b1-11-check-which-is-lipid", size=(FULL, H), kind="structure",
        alt="Four formulas in boxes. A: two long chains of carbon atoms joined by one ester group. B: two long chains, one of them bent, on glycerol, which also has a phosphate group with a minus and a nitrogen atom with a plus. C: a ring of five carbon atoms and one oxygen atom with five OH groups. D: three long chains on glycerol, each with an ester group.")
def f(c):
    page(c, FULL, H)
    for k, letter in enumerate("ABCD"):
        x, w = ((0.1, 5.25), (5.5, 7.86))[k % 2]
        y, h = ((3.55, 4.35), (0.1, 3.3))[k // 2]
        panel(c, x, y, x + w, y + h)
        tag(c, letter, x + 0.3, y + h - 0.3)
    b = 0.183
    left = zigzag((0.32, 5.75), 0, 13, b)
    c.path(left, color=INK, width=1.1)
    q = zigzag(left[-1], 0, 2, b, -1)
    c.segment(q[0], stop(q[0], q[1], 0.15), color=INK, width=1.0)
    c.segment(stop(q[2], q[1], 0.15), q[2], color=INK, width=1.0)
    group(c, q[1], "O")
    d = q[2] + (0, 0.36)
    c.segment(q[2], stop(q[2], d, 0.15), color=INK, width=1.0)
    twin(c, q[2], stop(q[2], d, 0.15), INK, 1.0, 1, 0.06)
    group(c, d, "O")
    c.path(zigzag(q[2], 0, 15, b, -1), color=INK, width=1.1)
    Phospholipid(c, (8.45, 6.45), b=0.335, tail=INK, head=INK)
    Bare(c, "beta-d-glucose", (2.75, 1.7), 0.52, letters=True, paint=lambda k: INK)
    Bare(c, "tristearin", (9.5, 1.75), 0.3, paint=lambda k: INK)

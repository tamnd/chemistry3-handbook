from _p8 import REPEL, STRUT, WATER, page, stack

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("p8-01-price-of-one-square", size=(FULL, 2.7), kind="particles",
        alt="Left, a block of balls in rows, four layers high, with a dashed line through its middle. Right, the block cut into two "
            "halves with a gap between them. The balls of the two new faces are orange. Two new faces, one missing neighbour each.")
def one_square(c):
    page(c, FULL, 2.7)
    s = 0.72
    stack(c, 0.9, 1.35, s, lambda i, j, k: True, lambda i, j, k: (WATER, 0.7), n=(4, 4, 3))
    c.segment((0.25, 1.35 + 1.5 * s), (4.6, 1.35 + 1.5 * s), color=REPEL, width=1.4, dash="dashed")
    c.text((2.3, 0.45), STRUT + "one block, one cut")
    c.arrow((4.95, 2.7), (5.75, 2.7), width=1.0)
    x = 6.6
    stack(c, x, 0.95, s, lambda i, j, k: True, lambda i, j, k: (REPEL, 0.45) if j == 1 else (WATER, 0.7), n=(4, 2, 3))
    stack(c, x, 4.15, s, lambda i, j, k: True, lambda i, j, k: (REPEL, 0.45) if j == 0 else (WATER, 0.7), n=(4, 2, 3))
    for i in range(4):
        c.segment((x + s * i, 4.15 - 0.5 * s), (x + s * i, 4.15 - 0.5 * s - 0.35), color=REPEL, width=1.6)
    for i in range(4):
        q = (x + s * i + 0.84 * s, 0.95 + s + 0.6 * s + 0.5 * s)
        c.segment(q, (q[0], q[1] + 0.35), color=REPEL, width=1.6)
    c.text((10.2, 3.75), STRUT + "two new faces", pos="right", gap=0)
    c.text((10.2, 3.2), STRUT + "one free bond end", pos="right", color=REPEL, gap=0)
    c.text((10.2, 2.75), STRUT + "for each molecule", pos="right", color=REPEL, gap=0)
